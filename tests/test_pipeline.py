"""Pruebas sin red: python -m unittest discover tests"""

import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
import core
import fetch_news
import ingest


def item(n, title="Cosecha de arroz en Panamá"):
    return {"url": f"https://www.prensa.com/{n}", "title": title,
            "seendate": "20240101T000000Z", "domain": "prensa.com"}


class PipelineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        (root / "wiki").mkdir()
        (root / "CLAUDE.md").write_text("schema")
        articles = root / "sources" / "articles"
        articles.mkdir(parents=True)
        for target, value in {
            "core.SOURCES_DIR": articles, "core.WIKI_DIR": root / "wiki",
            "core.PROCESSED_FILE": root / "sources" / "processed.json",
            "ingest.SOURCES_DIR": articles, "ingest.ROOT": root,
            "ingest.BATCH_FILE": root / "pending_ingest.json",
            "fetch_news.time.sleep": lambda s: None,
        }.items():
            patcher = mock.patch(target, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def fetch(self, items, text=None, **kwargs):
        """run_fetch con GDELT devolviendo `items` solo en la ventana más reciente."""
        calls = []

        def request(query, start, end):
            calls.append((start, end))
            return items if len(calls) == 1 else []
        with mock.patch("fetch_news._gdelt_request", request), \
                mock.patch("fetch_news.extract_full_text", return_value=text):
            saved = fetch_news.run_fetch(mode="gdelt", **kwargs)
        return saved, calls

    def test_query_uses_panama_fips_code(self):
        resp = mock.Mock()
        resp.json.return_value = {"articles": []}
        with mock.patch("fetch_news._get", return_value=resp) as get:
            query = fetch_news.gdelt_query({"gdelt": {"query_terms": ["crops", "farm animals"]}})
            fetch_news._gdelt_request(query, datetime(2024, 1, 1), datetime(2024, 1, 2))
        self.assertEqual(get.call_args.kwargs["params"]["query"],
                         '(crops OR "farm animals") sourcecountry:PM sourcelang:spanish')

    def test_gdelt_article_is_saved_and_ingestable_without_text(self):
        self.assertEqual(self.fetch([item(1)])[0], 1)
        [(_, article)] = ingest.find_pending()
        self.assertTrue(article["title_only"])

    def test_irrelevant_article_is_rejected_once(self):
        items = [item(1, "Accidente de tránsito en Panamá")]
        self.assertEqual(self.fetch(items, text="Un choque.")[0], 0)
        with mock.patch("fetch_news.enrich_with_fulltext") as enrich:
            self.fetch(items)
        enrich.assert_not_called()

    def test_foreign_news_in_panamanian_media_is_rejected(self):
        foreign = {**item(1, "Cosecha récord de arroz en Vietnam"),
                   "url": "https://www.panamaamerica.com.pa/economia/arroz-vietnam"}
        self.assertEqual(self.fetch([foreign])[0], 0)

    def test_passing_agro_mention_is_rejected(self):
        items = [item(1, "Gremios de Panamá cuestionan reformas electorales")]
        self.assertEqual(self.fetch(items, text="Industria, agricultura y comercio.")[0], 0)

    def test_windows_newest_first_and_open_one_is_retried(self):
        _, first = self.fetch([])
        self.assertGreater(first[0][0], first[-1][0])
        self.assertGreaterEqual(first[-1][0], datetime(2017, 1, 1))
        _, second = self.fetch([])
        self.assertLessEqual(len(second), 1)

    def test_limit_leaves_window_incomplete(self):
        self.fetch([item(1), item(2)], limit=1)
        self.assertEqual(core.load_processed()[fetch_news.GDELT_WINDOWS_KEY], [])
        self.assertEqual(self.fetch([item(1), item(2)])[0], 1)

    def test_truncated_window_is_split(self):
        def request(query, start, end):
            days = (end - start).days + 1
            return [item(f"{start:%Y%m%d}-{n}") for n in range(min(250, days * 100))]
        with mock.patch("fetch_news._gdelt_request", request):
            batch = fetch_news.fetch_gdelt_batch("q", datetime(2024, 1, 1), datetime(2024, 1, 8))
        self.assertEqual(len({a["url"] for a in batch}), 800)

    def test_mida_does_not_match_comida(self):
        config = {"search_terms": {"primary": ["MIDA"]}}
        self.assertFalse(fetch_news.is_agro_relevant("Festival de comida", config=config))
        self.assertTrue(fetch_news.is_agro_relevant("El MIDA anuncia", config=config))

    def test_mark_all_marks_the_prepared_batch(self):
        old = {**item(1), "date": "2018-01-01", "source": "x", "summary_raw": "nada"}
        best = {**item(2), "date": "2026-01-01", "source": "MIDA", "summary_raw": "arroz maíz"}
        for article in (old, best):
            core.save_article(article)
        core.save_processed({a["url"]: {"ingested": False} for a in (old, best)})
        ingest.run_prepare(limit=1)
        self.assertEqual(ingest.mark_all_ingested(), 1)
        processed = core.load_processed()
        self.assertTrue(processed[best["url"]]["ingested"])
        self.assertFalse(processed[old["url"]]["ingested"])

    def test_mark_ingested_ignores_meta_keys(self):
        core.save_processed({"_gdelt_windows": ["a"], "https://x/1": {"path": "p"}})
        self.assertTrue(ingest.mark_ingested("https://x/1"))


if __name__ == "__main__":
    unittest.main()
