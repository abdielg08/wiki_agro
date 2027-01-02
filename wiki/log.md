---
title: Log de Actividad del Wiki
type: overview
tags: [log, actividad]
last_updated: 2027-01-02
---

# Log de Actividad

> Registro cronológico append-only de ingestas, consultas y operaciones de mantenimiento.

---

## 2025-05-24 00:00
INIT: Wiki Agropecuario de Panamá inicializado
  Estructura: topics/, entities/, summaries/, index.md, log.md
  Metodología: Karpathy LLM Wiki (3 capas: sources → wiki → schema)
  Cobertura objetivo: noticias agropecuarias de Panamá 2015–2025
  Fuentes configuradas: MIDA, IDIAP, BDA, IICA, FAO, La Prensa, Panamá América, TVN, La Estrella
  Método histórico: GDELT API (gratuito, sin clave, cobertura 2015–2025)

## 2026-05-24 13:38
LINT: 8 páginas revisadas, 39 issues encontrados
  frontmatter:0, huérfanas:0, broken_links:39, stale:0, no_index:0

## 2026-05-24 15:04
LINT: 8 páginas revisadas, 39 issues encontrados
  frontmatter:0, huérfanas:0, broken_links:39, stale:0, no_index:0

## 2026-05-24 16:00
INGEST: 6 artículos semilla procesados (sesión Claude Code — metodología Karpathy)
  Artículos:
    - 20230915_mida_produccion-arroz-panama-2023 → summaries/ + topics/arroz.md actualizado
    - 20180620_laprensaeco_gusano-cogollero-crisis-maiz-2018 → summaries/ + topics/maiz.md creado + topics/plagas_enfermedades.md actualizado
    - 20160301_tvnnoticias_sequia-azuero-nino-2015-2016 → summaries/ + topics/cambio_climatico.md actualizado
    - 20220410_iica_platano-banano-exportaciones-fusarium → summaries/ + topics/platano_banano.md actualizado + topics/plagas_enfermedades.md actualizado
    - 20210815_bda_credito-agropecuario-pandemia-2020-2021 → summaries/ + topics/credito_financiamiento.md creado + entities/bda.md actualizado
    - 20240305_mida_politica-agropecuaria-mulino-2024 → summaries/ + topics/politicas_agropecuarias.md creado + entities/mida.md actualizado
  Páginas creadas: maiz.md, credito_financiamiento.md, politicas_agropecuarias.md
  Páginas actualizadas: arroz.md, plagas_enfermedades.md, cambio_climatico.md, platano_banano.md, mida.md, bda.md
  Summaries: 6 nuevos archivos en wiki/summaries/

## 2026-05-24 22:58
INGEST: 6 artículos marcados como ingestados por sesión Claude Code

## 2026-05-27 00:00
MAINTENANCE: Verificación automática de artículos pendientes
  Sin artículos pendientes — 6/6 artículos ya ingestados
  Total páginas wiki: 19 (8 topics, 3 entities, 6 summaries, 2 overview)
  Fuentes con cobertura: MIDA (2), TVNNoticias (1), LaPrensaEco (1), BDA (1), IICA (1)

## 2026-09-15 08:00
INGEST (routine automatizada): 10 artículos reales ingestados en dos lotes de 5.

**Lote 1** (todos sobre arroz/MIDA, prensa.com):
  - 20250724 — Productores temen pérdidas por importaciones en cosecha → summaries/ + topics/arroz.md, topics/precios_mercados.md (creado), entities/mida.md
  - 20241107 — Pérdidas por inundaciones (arroz, maíz, ganadería) en Veraguas → summaries/ + topics/arroz.md, topics/maiz.md, topics/cambio_climatico.md
  - 20220524 — Proyección de siembra ~90,000 ha arroz ciclo 2022-2023 → summaries/ + topics/arroz.md, entities/mida.md
  - 20240607 — Roberto Linares revisará subsidios en el Mida → summaries/ + topics/subsidios_programas.md (creado), topics/politicas_agropecuarias.md, entities/mida.md
  - 20240613 — Productores de arroz Panamá Este/Darién exigen pago de compensaciones → summaries/ + topics/arroz.md, topics/subsidios_programas.md, entities/mida.md

**Lote 2** (MIDA — gobierno, avicultura, clima, opinión):
  - 20260303 — Nuevo viceministro del Mida (renuncia de Ameglio) → summaries/ + topics/politicas_agropecuarias.md, entities/mida.md
  - 20230216 — Mida previene gripe aviar en Panamá Oeste → summaries/ + topics/avicultura.md (creado), topics/plagas_enfermedades.md, entities/mida.md
  - 20260224 — Opinión: agricultura de subsistencia a precisión exportadora → summaries/ + topics/politicas_agropecuarias.md, topics/tecnologia_innovacion.md (creado)
  - 20221022 — Mida refuerza controles influenza aviar frontera Colombia → summaries/ + topics/avicultura.md, topics/plagas_enfermedades.md, entities/mida.md
  - 20251007 — Boquete: Mida evalúa áreas afectadas por lluvias → summaries/ + topics/cambio_climatico.md, topics/chirique.md (creado), entities/mida.md

Páginas creadas: precios_mercados.md, subsidios_programas.md, avicultura.md, tecnologia_innovacion.md, chirique.md
Páginas actualizadas: arroz.md, maiz.md, cambio_climatico.md, politicas_agropecuarias.md, plagas_enfermedades.md, entities/mida.md
Summaries: 10 nuevos archivos en wiki/summaries/
Nota: el texto fuente de estos 10 artículos venía truncado (`summary_raw`, `full_text: null`); los resúmenes documentan explícitamente qué cifras/detalles no están disponibles en vez de inferirlos, para sostener la tasa de falsos positivos en 0%.

## 2026-09-15 08:20
BUG CRÍTICO ENCONTRADO Y CORREGIDO: `mark-all-ingested` marcaba artículos equivocados.

`scripts/ingest.py::mark_all_ingested()` seleccionaba los "primeros N pendientes" con
`find_pending()`, que ordena por archivo (orden alfabético). Pero `ingest` (el comando
que genera `pending_ingest.md` y que Claude realmente procesa) ordena por
`prioritize()` (score de prioridad). Como los dos órdenes no coinciden, cada corrida de
`mark-all-ingested` marcaba como `ingested: true` un conjunto de artículos DISTINTO al
que Claude acababa de procesar y escribir en el wiki. Efecto acumulado:
  - Los artículos realmente procesados por Claude quedaban `ingested: false` para siempre
    (riesgo de reprocesarlos/duplicar contenido en el wiki en una sesión futura).
  - Artículos alfabéticamente-primeros —incluidos varios falsos positivos nunca
    revisados— quedaban marcados `ingested: true` sin haber pasado por ningún control,
    violando la política de 0% falsos positivos de forma silenciosa.

**Fix aplicado**: `mark_all_ingested()` ahora parsea las URLs directamente de los
`mark-ingested '<url>'` al final de `pending_ingest.md` (el archivo que Claude acaba de
procesar), en vez de re-derivar la lista con un orden distinto. Ver `scripts/ingest.py`.

**Corrección de datos**: se revirtieron los 5 artículos marcados incorrectamente por
esta sesión (los 5 reales del Lote 1 se re-marcaron correctamente después del fix). De
esos 5, 3 resultaron genuinamente irrelevantes/fuera de alcance:
  - `archive.org/details/Cataloguedipter2SaoP`: FALSO POSITIVO — catálogo zoológico de
    dípteros de Brasil, sin relación con Panamá. Marcado `false_positive: true`.
  - 2 artículos de prensa.com (2007, 2010) sobre plagas y diagnóstico del Mida: no son
    falsos positivos temáticos, pero su fecha es anterior a la cobertura objetivo del
    wiki (2015-02-19 → hoy). Marcados `out_of_scope: true`.
  - Los otros 2 (trazabilidad 2019, "Horizonte agropecuario" 2019 — sequía en Panamá
    Este/Darién) son artículos legítimos y quedaron `ingested: false` para procesarse
    en una sesión futura normal.

## 2026-09-15 08:25
DIAGNÓSTICO — FALSOS POSITIVOS SISTÉMICOS en el pipeline de fetch (`fetch_ddg_search`).

Al revisar `sources/processed.json` completo se encontraron **17 artículos adicionales**
ya descargados (`ingested: false`, es decir, aún en la cola de pendientes) que NO son
sobre agro panameño: MITI/MIDA de Malasia, "MIDA" (Military Installation Development
Authority) de Utah — 3 notas sobre centros de datos —, granjas y política agrícola de
Aragón (España) x4, agricultura en Brasil, Arabia Saudita, Mozambique y Maine (EE.UU.),
New York Farm Bureau, un paper de IEEE sobre IoT genérico, y un sitio de patrimonio
UNESCO en Irán. Ninguno menciona a Panamá en su texto. Todos se marcaron
`false_positive: true` con su razón documentada en `sources/processed.json` (no se
creó contenido de wiki para ninguno).

Además se etiquetaron retroactivamente (con `false_positive: true`) 7 artículos que ya
estaban marcados `ingested: true` desde antes de esta sesión (4 de thestar.com.my
—Malasia—, fox13now.com —Utah—, una página genérica de worldbank.org, y un paper de
IEEE) — coincide exactamente con los "7 falsos positivos" reportados en la auditoría
del 2026-06-22 en `wiki/metrics.md`, que ya los había excluido de la cola pero sin
dejar la razón documentada en processed.json.

**Causa raíz identificada**: `fetch_ddg_search()` en `scripts/fetch_news.py` (búsqueda
DuckDuckGo configurada en `config/sources.yaml` → `web_searches`) solo filtraba con
`is_agro_relevant()` (términos genéricos de agro, incluye "MIDA") pero — a diferencia
de los fetchers de RSS y GDELT en el mismo archivo — NO aplicaba `_is_panama_related()`
ni `_is_blocked_domain()`. La consulta usa `site:prensa.com ... OR MIDA OR ...`, y el
operador `site:` de DDG no se respeta de forma confiable cuando la query tiene cláusulas
OR, por lo que se filtran resultados de dominios y países completamente ajenos
(coincidiendo solo en la palabra "MIDA" u otros términos agro genéricos).

**Fix aplicado**: se agregó el mismo guardián de relevancia Panamá
(`_is_blocked_domain(url) or not _is_panama_related(title, url)`) a `fetch_ddg_search()`,
igualando su comportamiento al de `fetch_rss()` y `fetch_gdelt_batch()`. Ver
`scripts/fetch_news.py`.

**Cola de pendientes después de la limpieza**: 14 artículos, todos verificados como
genuinamente sobre agro/MIDA panameño (revisados manualmente por título y fecha).

**Recomendación para sesiones futuras**: seguir revisando `sources/processed.json` en
busca de nuevos falsos positivos de `fetch_ddg_search()` hasta confirmar, en una corrida
real de GitHub Actions con el fix desplegado, que ya no aparecen resultados de dominios
no panameños.

## 2026-09-15 08:30
DIAGNÓSTICO CRÍTICO — GitHub Actions (`wiki_daily.yml`) lleva 8 ejecuciones diarias
consecutivas fallando (2026-09-07 → 2026-09-14), sin producir ningún commit nuevo en
`sources/`. Esto excede el umbral de falla definido en CLAUDE.md ("3 días consecutivos
sin nuevos artículos").

**Evidencia** (vía GitHub Actions API):
  - Última ejecución **exitosa**: run #103, 2026-09-06 13:50–13:56 UTC (~5.5 min,
    duración normal de un fetch real) → commit `24cfc3c` "6 artículos nuevos descargados"
  - Runs #104 a #111 (2026-09-07 a 2026-09-14, uno por día): **conclusion: failure**,
    cada uno completado en **~3 segundos** — muy por debajo del tiempo mínimo de un fetch
    real (RSS+DDG+GDELT tardan minutos). El patrón es consistente con un **fallo de
    arranque del job** (falla antes de ejecutar cualquier paso del workflow: checkout,
    setup-python, o el script de fetch), no con un bug en la lógica de `fetch_news.py`
    o `fetch_historical.py`.
  - Los logs de esas ejecuciones ya **expiraron** (HTTP 404 al solicitarlos vía API) al
    momento de este diagnóstico, por lo que no fue posible obtener el mensaje de error
    exacto desde esta sesión.

**Causas más probables a revisar manualmente** (requieren acceso a la configuración
del repositorio/organización en GitHub, fuera del alcance de esta sesión):
  1. Cuota de minutos de GitHub Actions agotada (billing) — causa típica de fallos
     instantáneos y consistentes en todas las ejecuciones programadas.
  2. Cambio en permisos del `GITHUB_TOKEN` o en la protección de la rama `main` que
     bloquee el `permissions: contents: write` que el workflow requiere para commitear.
  3. El workflow fue deshabilitado o pausado a nivel de repositorio (Settings → Actions).

**Acción recomendada**: el usuario debe revisar
https://github.com/abdielg08/wiki_agro/actions/runs/34870292147 (última ejecución
fallida) mientras el log siga disponible, y validar cuota de Actions / configuración de
permisos. Esta sesión no tiene visibilidad de facturación ni de configuración a nivel
de organización.

**Impacto en el backlog**: no es crítico de inmediato — quedan 14 artículos genuinos
pendientes de ingesta (suficiente para ~3 sesiones de routine más), pero si el fetch no
se restablece, el backlog se agotará en pocos días y el backfill histórico 2015→hoy
quedará detenido.

## 2026-09-15 08:15
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-09-15 08:18
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-09-15 08:25
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-09-15 08:28
LINT: 35 páginas revisadas, 40 issues encontrados
  frontmatter:0, huérfanas:1, broken_links:29, stale:9, no_index:1

## 2026-09-15 08:28
LINT: 35 páginas revisadas, 40 issues encontrados
  frontmatter:0, huérfanas:1, broken_links:29, stale:9, no_index:1

## 2026-09-15 08:29
LINT: 35 páginas revisadas, 40 issues encontrados
  frontmatter:0, huérfanas:1, broken_links:29, stale:9, no_index:1

## 2026-09-23 (sesión Claude Code — RECUPERACIÓN + FIX TRANSMISIÓN)
RECOVERY: El wiki construido por las routines nunca llegaba a main.
  Causa: sesiones de routine con outcome-branch propio + PR draft sin mergear.
  Resultado: 273 ramas claude/modest-galileo-* con trabajo huérfano.
  Acción:
    - Recuperado el wiki más avanzado (rama modest-galileo-b0de9d):
      16 summaries, 13 topics, 3 entities → traído a main.
    - processed.json reconstruido: 18 ingestados reales, 25 falsos positivos
      marcados skipped (Utah, España, Malasia, Saudita, Mozambique...), 14 reales pendientes.
    - FIX: fetch_ddg_search() ahora aplica _is_blocked_domain + _is_panama_related
      (era la fuga de falsos positivos que GDELT/RSS ya bloqueaban).
    - NUEVO: .github/workflows/promote_wiki.yml — auto-promueve wiki/ +
      processed.json de ramas claude/** a main (arregla el Sísifo).

## 2026-09-25 08:10 (routine automatizada — INGEST)
INGEST: 5 artículos procesados (todos verificados como genuinamente sobre agro panameño, 0 falsos positivos)
  Artículos:
    - 20250228_prensacom_economia-cartera-de-credito-agropecuario-de-banco-nacional-d → summaries/ + topics/credito_financiamiento.md actualizado + topics/darien_comarca.md creado
    - 20200827_prensacom_impresa-economia-los-subsidios-acaparan-los-fondos-del-mida → summaries/ + topics/subsidios_programas.md actualizado + entities/mida.md actualizado
    - 20200801_prensacom_provincias-fijan-medidas-para-prevenir-casos-de-la-covid-19 → summaries/ + topics/cafe_cacao.md creado + topics/chirique.md actualizado
    - 20191115_prensacom_impresa-economia-agroturismo-temporada-cosecha_0_5442205773 → summaries/ únicamente (fuente severamente truncada, sin datos verificables suficientes para actualizar topics/entities sin especular)
    - 20220831_prensacom_economia-el-mida-y-el-ima-quedan-con-presupuestos-reducidos → summaries/ + topics/subsidios_programas.md actualizado + entities/mida.md actualizado + entities/ima.md creado
  Páginas creadas: topics/darien_comarca.md, topics/cafe_cacao.md, entities/ima.md
    (nota: darien_comarca.md y cafe_cacao.md ya estaban referenciados desde wiki/index.md y topics/chirique.md
    como broken links preexistentes — esta ingesta los resuelve)
  Páginas actualizadas: topics/credito_financiamiento.md, topics/subsidios_programas.md, topics/chirique.md, entities/mida.md, wiki/index.md
  Nota sobre calidad de fuente: los 5 artículos de sources/articles/ solo tienen `summary_raw` truncado
    (campo `full_text` es null en el JSON), por lo que los resúmenes documentan explícitamente el
    truncamiento y evitan inventar cifras o hechos no verificables.

## 2026-09-25 08:16
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-09-25 (routine automatizada — DIAGNÓSTICO paso 5)
DIAGNÓSTICO: 0 artículos nuevos llegaron a sources/articles/ hoy (2026-09-25).
  Verificación vía git log -- sources/: el último commit "chore(sources)" con
  contenido nuevo es 24cfc3c (2026-09-06, 6 artículos), run de GitHub Actions #103
  (id 34037328987) — esa fue la última ejecución EXITOSA del workflow
  "Wiki Agropecuario — Fetch Diario".
  Verificación vía GitHub Actions API (mcp__github__actions_list / get_job_logs):
    - Runs #104 a #121 (2026-09-07 → 2026-09-24): 18 corridas diarias consecutivas,
      TODAS con status=completed, conclusion=failure.
    - Duración de cada corrida fallida: 3-4 segundos (job único
      "Fetch artículos → Commit a sources/"), frente a ~6-8 minutos de una corrida
      exitosa normal — mismo patrón de fallo de arranque ya documentado el 2026-09-15
      (entonces eran 8 fallos; ahora son 18: el problema NO se resolvió y empeoró).
    - Logs del job ya expirados (HTTP 404 vía get_job_logs) — no se puede leer el
      mensaje de error exacto desde esta sesión; requiere revisión manual del run
      más reciente en la UI de GitHub mientras los logs sigan disponibles:
      https://github.com/abdielg08/wiki_agro/actions/runs/36021398821
  Días sin artículos nuevos: 19 (desde 2026-09-06) — supera ampliamente el umbral
  de 3 días de CLAUDE.md.
  Causa probable (sin cambios respecto al 2026-09-15): cuota de minutos de Actions
  agotada, cambio de permisos de GITHUB_TOKEN/protección de rama, secreto faltante,
  o workflow pausado a nivel de repositorio. Ninguna de estas causas es diagnosticable
  ni corregible desde una sesión de Claude Code — requiere que el usuario
  (abdielg08) revise GitHub Settings → Actions / Billing.
  Impacto en el backlog: quedan 9 artículos genuinos pendientes de ingesta
  (~2 sesiones más de routine); si el fetch no se restablece, el backfill histórico
  2015→hoy quedará detenido por completo una vez agotado ese backlog.
  wiki/metrics.md actualizado con estas cifras.

## 2026-09-25 (routine automatizada — FIX BUG mark_all_ingested)
FIX: se detectó que `python wiki_agro.py mark-all-ingested --limit 5` marcaba como
  ingestados un conjunto de artículos DISTINTO al que `ingest --limit 5` había
  mostrado realmente en pending_ingest.md (mismo bug que el log de 2026-09-15 decía
  haber corregido, pero el fix no estaba presente en scripts/ingest.py de main —
  probablemente se perdió en el problema de "ramas huérfanas" documentado en la
  recuperación del 2026-09-23).
  Causa raíz: `mark_all_ingested()` llamaba a `find_pending(limit=limit)`, que
  ordena los pendientes por orden alfabético de archivo (`sorted(glob(...))`),
  mientras que `run_prepare()` (usado por `ingest`) ordena por `prioritize(...,
  strategy="score")`. Ambos órdenes difieren, así que "los primeros N pendientes"
  de cada función casi nunca coincidían.
  Efecto detectado esta sesión: de los 5 artículos realmente procesados en esta
  ingesta (Banco Nacional $714.1M, subsidios acaparan fondos Mida, Covid-19 cosecha
  café, agroturismo, MIDA/IMA presupuestos 2023), mark-all-ingested solo marcó 1
  correctamente (agroturismo, por coincidencia) y marcó 4 artículos incorrectos
  como ingestados sin que se les hubiera creado ninguna página de wiki
  (rol-trazabilidad-agricultura-moderna, Impulsan-desarrollo-agricultura-familiar,
  Horizonte-agropecuario, MIDA-presenta-plan-contingencia-verano).
  Corrección aplicada:
    1. sources/processed.json: revertidos los 4 artículos marcados por error a
       `ingested: false` (quedan pendientes genuinos, se procesarán en una sesión
       futura); confirmados como `ingested: true` los 5 artículos realmente
       procesados en esta sesión.
    2. scripts/ingest.py: `mark_all_ingested()` reescrito para leer las URLs
       directamente de `pending_ingest.md` (nueva función
       `urls_from_pending_ingest()`, vía regex sobre las líneas `- **URL**: ...`)
       en vez de re-derivar la lista de pendientes. Esto garantiza que se marquen
       exactamente los artículos que Claude realmente leyó y procesó,
       independientemente del algoritmo de priorización usado por `ingest`.
    3. Verificado: `mark-all-ingested --limit 5` ahora es idempotente y devuelve
       las mismas 5 URLs de pending_ingest.md en ejecuciones repetidas.
  Impacto: sin este fix, el backlog reportado por `stats` habría quedado
  permanentemente desincronizado del contenido real del wiki, y los 4 artículos
  marcados por error nunca se habrían vuelto a ofrecer para ingesta real.

## 2026-09-25 08:20
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-09-25 (routine automatizada — INGEST, sesión 2)
INGEST: 5 artículos procesados (todos verificados como genuinamente sobre agro/MIDA panameño, 0 falsos positivos)
  Artículos:
    - 20250816_prensacom_iica-cooperacion-agropecuaria-argentina → summaries/ + entities/iica_panama.md creado + entities/mida.md actualizado + topics/politicas_agropecuarias.md (referenciado, no editado en esta sesión)
    - 20220324_prensacom_mida-alerta-zoosanitaria-influenza-aviar → summaries/ + topics/avicultura.md actualizado + topics/plagas_enfermedades.md actualizado + entities/mida.md actualizado
    - 20240828_prensacom_agricultura-vertical-iica-lechuga → summaries/ + topics/tecnologia_innovacion.md actualizado + topics/hortalizas.md creado + entities/iica_panama.md actualizado
    - 20200731_prensacom_mida-llegada-cebolla-importada → summaries/ + topics/hortalizas.md actualizado + topics/precios_mercados.md actualizado + entities/mida.md actualizado
    - 20191121_prensacom_valderrama-niega-irregularidades-planilla-mida → summaries/ + entities/mida.md actualizado (sección nueva: Gobernanza y Transparencia Institucional)
  Páginas creadas: entities/iica_panama.md (resuelve broken link preexistente en wiki/index.md), topics/hortalizas.md (resuelve broken link preexistente en wiki/index.md)
  Páginas actualizadas: topics/avicultura.md, topics/plagas_enfermedades.md, topics/tecnologia_innovacion.md, topics/precios_mercados.md, entities/mida.md, wiki/index.md
  Summaries: 5 nuevos archivos en wiki/summaries/
  Nota sobre calidad de fuente: los 5 artículos de sources/articles/ solo tienen `summary_raw` truncado
    (campo `full_text` es null en el JSON). El artículo de la alerta zoosanitaria de influenza aviar (2022-03-24)
    fue una excepción con texto completo y verificable. Para el resto, los resúmenes documentan explícitamente
    el truncamiento (p. ej. discrepancia sin conciliar entre "20,000 quintales" del titular y "10 contenedores"
    del cuerpo en el artículo de cebolla) y evitan inventar cifras o hechos no verificables.

## 2026-09-25 16:16
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-09-25 16:17
LINT: 50 páginas revisadas, 35 issues encontrados
  frontmatter:0, huérfanas:1, broken_links:24, stale:9, no_index:1

## 2026-09-25 16:17
LINT: 50 páginas revisadas, 35 issues encontrados
  frontmatter:0, huérfanas:1, broken_links:24, stale:9, no_index:1

## 2026-09-25 (sesión 2 — DIAGNÓSTICO paso 5, RECUPERACIÓN FETCH)
DIAGNÓSTICO: pendientes de ingesta = 4 tras esta sesión (no llegó a 0), pero se
  verificó igualmente el estado del fetch por el diagnóstico previo aún activo.

Vía `git log -- sources/`: apareció un nuevo commit `d2ce3db` "chore(sources): 0
  artículos nuevos descargados [skip ci]" con timestamp 2026-09-25 15:49 — el primer
  commit de `chore(sources)` desde `24cfc3c` (2026-09-06). Además, `_gdelt_windows`
  en `sources/processed.json` subió de 79 a 80.

Verificación vía GitHub Actions API (mcp__github__actions_list/actions_get) sobre el
  workflow "Wiki Agropecuario — Fetch Diario" (wiki_daily.yml):
  - **Run #122** (id 36155796208, 2026-09-25 15:40:48–15:49:32 UTC, **~8m44s**,
    conclusion=**success**) — desglose por paso confirma que NO fue un falso positivo:
    el paso "Fetch artículos nuevos" corrió 15:41:04→15:49:26 (~8m22s), un ciclo real
    de GDELT/RSS, no un fallo de arranque. Terminó con un commit normal de "0 artículos
    nuevos" — resultado legítimo (no toda ventana trae contenido), no una falla.
  - Runs #104–#121 (2026-09-07 → 2026-09-24, 18 corridas): TODAS con conclusion=failure,
    duración 4-40s (mayoría 4-6s) — confirma el patrón de fallo de arranque ya
    diagnosticado el 2026-09-15 y el 2026-09-25 (sesión 1).
  - El run #121 (2026-09-24) incluyó el commit "fix(promote): checkout completo de
    rama en vez de fetch por SHA (#306)", pero ESE run igual falló en 4s. El efecto
    del fix solo se reflejó a partir del run #122 al día siguiente — sugiere que #306
    (o algo aplicado junto con él) fue la causa raíz del fallo de arranque, aunque no
    se pudo confirmar el mecanismo exacto porque los logs de los runs #104-#121 ya
    expiraron (HTTP 404 al intentar leerlos vía `get_job_logs`).

**Conclusión**: el fetch automático de GitHub Actions está **RECUPERADO** a partir del
  run #122 (2026-09-25), cerrando una racha de 18 fallos consecutivos (#104-#121,
  2026-09-07 → 2026-09-24). El indicador "días sin artículos NUEVOS" permanece en 19
  (sin cambio) porque la corrida de hoy, aunque exitosa, no encontró contenido nuevo en
  la ventana procesada — esto es distinto de una falla del pipeline y no debe
  confundirse con ella.

**Acción recomendada**: monitorear las próximas 1-2 corridas diarias programadas
  (~15:40 UTC) para confirmar que la recuperación es estable y no un caso aislado.
  `wiki/metrics.md` actualizado con estas cifras.

## 2026-09-25 16:17
LINT: 50 páginas revisadas, 35 issues encontrados
  frontmatter:0, huérfanas:1, broken_links:24, stale:9, no_index:1

## 2026-09-26 00:19
INGEST: 4 artículos marcados como ingestados por sesión Claude Code

## 2026-09-26 (routine automatizada — FIX BUG mark_all_ingested, recurrencia)
FIX: el mismo bug de `mark_all_ingested()` ya documentado y "corregido" el 2026-09-25
  (ver entrada "FIX BUG mark_all_ingested" de esa fecha) estaba de vuelta: al iniciar
  esta sesión, `scripts/ingest.py` seguía llamando a `find_pending(limit=limit)` dentro
  de `mark_all_ingested()`, es decir, el fix documentado nunca llegó a `main` (se perdió
  de nuevo, probablemente en el mismo problema de ramas huérfanas de la recuperación
  del 2026-09-23).
  Evidencia del efecto: al ejecutar `stats`, los 4 "Pendientes de ingesta" resultaron
  ser exactamente los 4 artículos que la sesión 2 del 2026-09-25 SÍ procesó por completo
  (summaries + topics/entities creados: iica-cooperación-argentina, alerta zoosanitaria
  influenza aviar, agricultura vertical IICA, cebolla importada), mientras que
  `mark-all-ingested --limit 5` de esa sesión anterior había marcado como ingestados,
  en su lugar, 4 artículos DISTINTOS sin ninguna página de wiki creada
  (rol-trazabilidad-agricultura-moderna, Impulsan-desarrollo-agricultura-familiar,
  Horizonte-agropecuario, MIDA-presenta-plan-contingencia-verano) — el mismo patrón de
  desincronización, solo que con otro conjunto de artículos.
  Corrección aplicada (esta vez verificada en el código, no solo en el log):
    1. sources/processed.json: revertidos a `ingested: false` los 4 artículos marcados
       por error (rol-trazabilidad, Impulsan-desarrollo-agricultura-familiar,
       Horizonte-agropecuario, MIDA-presenta-plan-contingencia-verano); confirmados
       `ingested: true` los 4 artículos realmente procesados en la sesión 2 del
       2026-09-25 (iica-cooperación-argentina, alerta zoosanitaria, agricultura
       vertical IICA, cebolla importada).
    2. scripts/ingest.py: se implementó `urls_from_pending_ingest()` (regex sobre las
       líneas `- **URL**: ...` de `pending_ingest.md`) y se reescribió
       `mark_all_ingested()` para leer esas URLs directamente en vez de volver a llamar
       a `find_pending()`. Esto es exactamente el fix que la entrada de log del
       2026-09-25 decía haber aplicado, pero que no estaba presente en el archivo real.
    3. Verificado en esta sesión: tras el fix, `mark-all-ingested --limit 5` marcó
       exactamente los 4 artículos listados en el `pending_ingest.md` vigente (los 4
       procesados hoy, ver entrada INGEST siguiente) — ninguno de más, ninguno de menos.
  Nota para sesiones futuras: si este bug reaparece por tercera vez, revisar si el
  archivo `scripts/ingest.py` de `main` realmente contiene `urls_from_pending_ingest`
  antes de asumir que el fix sigue vigente — el mecanismo por el cual fixes previos se
  han perdido dos veces (ramas huérfanas / problemas de merge a main) no se ha
  diagnosticado ni resuelto de raíz.

## 2026-09-26 (routine automatizada — INGEST)
INGEST: 4 artículos procesados (todos verificados como genuinamente sobre agro
  panameño, 0 falsos positivos)
  Artículos:
    - 20191015_prensacom_mida-plan-contingencia-verano-los-santos (MIDA, Los Santos/Azuero,
      2019-10-15) → summaries/ + topics/agua_riego.md creado + topics/azuero.md creado +
      topics/cambio_climatico.md actualizado + entities/mida.md actualizado
    - 20190825_prensacom_horizonte-agropecuario-sequia-ganado-darien (opinión, Panamá
      Este/Darién, 2019-08-25) → summaries/ + topics/ganaderia_bovina.md creado +
      topics/cambio_climatico.md actualizado + topics/darien_comarca.md actualizado
    - 20191011_prensacom_impulsan-desarrollo-agricultura-familiar (2019-10-11) →
      summaries/ + topics/seguridad_alimentaria.md actualizado (completa placeholders
      pendientes desde 2025-05-24) + topics/politicas_agropecuarias.md actualizado
    - 20190726_prensacom_rol-trazabilidad-agricultura-moderna (2019-07-26) →
      summaries/ + topics/comercio_exterior.md creado + topics/tecnologia_innovacion.md
      actualizado
  Páginas creadas: topics/agua_riego.md, topics/azuero.md, topics/ganaderia_bovina.md,
    topics/comercio_exterior.md — las 4 resuelven broken links preexistentes en
    wiki/index.md (ya referenciados desde la taxonomía de CLAUDE.md, señalados en el
    LINT del 2026-09-25 como parte de los 24 broken_links)
  Páginas actualizadas: topics/cambio_climatico.md, topics/darien_comarca.md,
    topics/seguridad_alimentaria.md, topics/politicas_agropecuarias.md,
    topics/tecnologia_innovacion.md, entities/mida.md, wiki/index.md
  Summaries: 4 nuevos archivos en wiki/summaries/
  Nota sobre calidad de fuente: los 4 artículos de sources/articles/ solo tienen
    `summary_raw` truncado a ~300 caracteres (campo `full_text` es null en los 4 JSON).
    Todos son de 2019, La Prensa. Los resúmenes y páginas de topics documentan
    explícitamente el truncamiento en cada caso (p. ej. la nota de trazabilidad se corta
    justo al introducir "En Panamá el...", y la de agricultura familiar no identifica la
    institución responsable del "impulso" mencionado en el titular) y evitan inventar
    cifras o atribuciones institucionales no verificables.
  Nota de mantenimiento (no bloqueante): entities/mida.md ya excedía el límite de 800
    palabras de CLAUDE.md antes de esta sesión (~1,234 palabras); la actualización de
    hoy fue mínima (una entrada de 2 líneas) para no agravar la violación. Pendiente de
    una sesión de LINT dedicada a dividir o resumir esa página.

## 2026-09-26 (routine automatizada — DIAGNÓSTICO)
`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos ingestados) →
  se salta directo a diagnóstico avanzado (Paso 4/5 de CLAUDE.md), sin ingesta nueva
  en esta sesión.

**Causa raíz del bug recurrente de `mark_all_ingested()` — CONFIRMADA (cuarta
recurrencia detectada, no corregida por tercera vez como se pensaba)**:
  Al revisar `scripts/ingest.py` en `main` (tras `git pull origin main`), el fix
  documentado como aplicado el 2026-09-15, 2026-09-25 y 2026-09-26 (sesión anterior,
  PR #315) **seguía ausente** — `grep urls_from_pending_ingest scripts/ingest.py`
  no encontró nada. Se re-implementó el fix por cuarta vez (idéntico a las anteriores).
  Pero esta vez se investigó el mecanismo de pérdida en vez de solo re-aplicar el
  parche:
  - `.github/workflows/promote_wiki.yml` promueve automáticamente a `main` en cada
    push a una rama `claude/**` que toque `wiki/**` o `sources/processed.json` — pero
    la línea `git checkout "$SRC_SHA" -- wiki/ sources/processed.json` **excluye
    deliberadamente `scripts/`** (comentario del propio archivo: "rutas restringidas
    por seguridad").
  - Cada sesión de routine arranca su rama desde `main` y hace push únicamente a esa
    rama (no a `main` directamente); el contenido de `wiki/` llega a `main` vía el bot,
    pero cualquier fix en `scripts/*.py` queda atrapado en un Pull Request que solo un
    humano puede mergear.
  - Se encontraron **3 Pull Requests abiertos como draft, sin mergear, cada uno con el
    mismo fix de `mark_all_ingested()` aplicado de forma independiente**: #313
    (2026-09-15/25), #314 (2026-09-25 sesión 2), #315 (2026-09-26 sesión anterior). El
    contenido de `wiki/` de los tres ya llegó a `main` vía el bot de promoción (por eso
    `stats` no muestra inconsistencias de contenido), pero el fix de código en
    `scripts/ingest.py` de los tres sigue exclusivamente en sus ramas.
  - **Esta es la causa raíz real de la recurrencia**: no es que el fix se pierda por
    "ramas huérfanas" (hipótesis de sesiones anteriores), sino que el mecanismo de
    promoción automática nunca tuvo alcance para promover `scripts/`, y ningún humano
    ha mergeado todavía ninguno de los 3 PRs que sí contienen el fix.
  Acción tomada: se abrió un PR nuevo y limpio (rama `claude/modest-galileo-bpddlo`,
  base `main` actualizado) que contiene **solo** el fix de `scripts/ingest.py` (sin
  contenido de wiki duplicado, para evitar conflictos de merge con los otros 3 PRs
  obsoletos) — ver enlace del PR en el historial de GitHub. Se notificó al usuario que
  se requiere una acción manual: mergear ese PR (o cualquiera de los 3 anteriores) y
  cerrar los duplicados, o el bug volverá a aparecer en la próxima sesión con
  pendientes > 0.
  **Nota para sesiones futuras**: si este bug reaparece, el diagnóstico ya no es
  necesario — el problema es 100% conocido (ver arriba). Verificar directamente si hay
  un PR de `scripts/ingest.py` pendiente de mergear antes de re-implementar el fix por
  quinta vez.

Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`): sin cambios respecto a la
  sesión anterior (2026-09-26, 00:2x UTC). Última corrida fue el run #122
  (2026-09-25T15:40:48Z, éxito, ~8m44s, 0 artículos nuevos). Verificado vía
  `actions_list` que no hay corridas nuevas desde entonces — consistente con que la
  próxima corrida diaria programada (~15:40 UTC) todavía no ha ocurrido al momento de
  esta sesión (~08:10 UTC del 2026-09-26). "Días sin artículos nuevos" se mantiene en
  20 (último contenido nuevo: 2026-09-06). No hay evidencia de fallo — es una espera
  normal dentro de la ventana entre corridas diarias.

`wiki/metrics.md` actualizado con estos hallazgos.

## 2026-09-26 16:10 UTC (routine automatizada — DIAGNÓSTICO, sesión 3)
`git pull origin main`: rama al día, sin commits nuevos que integrar.
`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos ingestados) →
  se salta directo al diagnóstico avanzado (Paso 5 del prompt de routine), sin
  ingesta nueva en esta sesión.

**Bug de `mark_all_ingested()` — NO re-implementado (siguiendo la nota de la sesión
anterior)**: se confirmó vía `grep urls_from_pending_ingest scripts/ingest.py` que el
fix sigue ausente de `main` (quinta vez que se comprueba su ausencia). Tal como
recomendó la sesión anterior, esta vez NO se reaplicó el parche — en su lugar se
verificó si ya existe un PR con el fix pendiente de merge:
  `list_pull_requests(state=open)` confirma que el PR **#316**
  ("fix: mark_all_ingested lee URLs de pending_ingest.md (recurrencia #4) +
  diagnóstico", rama `claude/modest-galileo-bpddlo`, abierto 2026-09-26T08:13Z) ya
  contiene el fix, además de los 3 duplicados previos sin mergear: #313
  (2026-09-25), #314 (2026-09-25), #315 (2026-09-26). El contenido de `wiki/` de los
  4 ya está en `main` vía el bot de promoción; solo falta que un humano mergee **uno**
  de los 4 (se recomienda #316 por ser el más reciente y el único que incluye el
  diagnóstico de causa raíz completo) y cierre los otros 3 como duplicados. Abrir un
  quinto PR con el mismo fix no aporta nada — el cuello de botella es 100% humano, no
  técnico. No se tocó `scripts/ingest.py` en esta sesión.

Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`): **corrida diaria
programada SÍ ejecutó hoy** — run **#123** (id 36249766315, 2026-09-26T14:48:35Z–
14:55:58Z, ~7m23s, conclusion=success), la segunda corrida exitosa consecutiva tras
la recuperación confirmada en la sesión anterior (run #122). El commit resultante en
`main` (`9834ab6`, "chore(sources): 0 artículos nuevos descargados [skip ci]")
confirma que el job corrió el ciclo completo GDELT/RSS pero no encontró contenido
nuevo que no estuviera ya en `sources/processed.json`. Verificado con
`sources/processed.json`: `_gdelt_windows` subió de 80 → **82** (avanzó 2 ventanas
más entre las corridas #122 y #123), pero el último artículo con `saved_at` real
sigue siendo del 2026-09-06 — "Días sin artículos nuevos" sube a **20**. El fetch
diario está funcionando de forma estable (2/2 corridas exitosas desde la
recuperación), pero las ventanas GDELT que está explorando ahora ya no producen
artículos nuevos: con 82 ventanas completadas (muy por encima del umbral de 45 de
CLAUDE.md), esto es consistente con "rango de fechas agotado" — probablemente hace
falta expandir el rango de búsqueda de GDELT (fechas más recientes o períodos
2015-2018 con baja cobertura mediática) o revisar si las fuentes RSS (IICA, La
Prensa) siguen devolviendo artículos nuevos. No es indicio de fallo del job, sino de
saturación del backlog actual de ventanas.

`wiki/metrics.md` actualizado con estos hallazgos.

## 2026-09-27 00:10 UTC (routine automatizada — DIAGNÓSTICO, sesión 4)
`git pull origin main`: rama al día, sin commits nuevos que integrar.
`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos ingestados) →
  se salta directo al diagnóstico avanzado (Paso 5), sin ingesta nueva en esta
  sesión.

**Bug de `mark_all_ingested()` — sigue sin fix en `main` (sexta comprobación)**:
`grep urls_from_pending_ingest scripts/ingest.py` no encuentra coincidencias — el
fix continúa ausente. Siguiendo la nota de sesiones anteriores, NO se reaplicó el
parche. Se verificó `list_pull_requests(state=open)`: ahora hay **5 PRs abiertos
como draft sin mergear**: #313 (2026-09-25), #314 (2026-09-25), #315 (2026-09-26),
#316 (2026-09-26, contiene el fix + diagnóstico de causa raíz completo) y **#317**
(nuevo desde la última sesión, 2026-09-26T16:12Z, "diagnóstico 2026-09-26 sesión 3,
0 pendientes" — este último es solo diagnóstico, no reintroduce el fix). El
contenido de `wiki/` de los 5 ya llegó a `main` vía el bot de promoción (por eso
`stats` y los archivos de wiki reflejan las sesiones anteriores correctamente); el
fix de `scripts/ingest.py` sigue exclusivamente en la rama de #316. **Sin acción de
código en esta sesión** — se reitera la recomendación: el usuario debe mergear el
PR #316 (o cualquiera de #313/#314/#315) y cerrar los 4 restantes como duplicados/
obsoletos para desbloquear el fix de forma permanente. No abrir un sexto PR con el
mismo fix.

Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`): sin corridas nuevas desde
el run **#123** (2026-09-26T14:48:35Z–14:55:58Z, éxito, ~7m23s, 0 artículos nuevos).
Verificado vía `actions_list` (`total_count=123`, el run #123 sigue siendo el más
reciente) — consistente con que la próxima corrida diaria programada (~15:40 UTC)
aún no ha ocurrido al momento de esta sesión (~00:10 UTC del 2026-09-27).
`sources/processed.json`: `_gdelt_windows` se mantiene en **82** (sin cambio desde
la sesión anterior, como es esperable sin una corrida nueva). Último artículo con
contenido genuinamente nuevo sigue siendo del 2026-09-06 (run #103) — "Días sin
artículos nuevos" sube a **21**. No hay evidencia de fallo del job; es una espera
normal dentro de la ventana entre corridas diarias, pero el backlog de ventanas
GDELT sigue sin producir contenido nuevo desde hace 2 corridas consecutivas
exitosas (#122, #123) — se mantiene la recomendación de evaluar expandir el rango
de fechas GDELT o auditar la cobertura real de las fuentes RSS (IICA, La Prensa) en
una futura sesión de mantenimiento.

`wiki/metrics.md` actualizado con estos hallazgos.

## 2026-09-27 08:10 UTC (routine automatizada — DIAGNÓSTICO, sesión 5)
`git pull origin main`: rama al día, sin commits nuevos que integrar.
`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos ingestados) →
  se salta directo al diagnóstico avanzado (Paso 5), sin ingesta nueva en esta
  sesión.

**Bug de `mark_all_ingested()` — sigue sin fix en `main` (séptima comprobación)**:
`grep urls_from_pending_ingest scripts/ingest.py` no encuentra coincidencias — el
fix continúa ausente. Siguiendo la nota explícita de la sesión anterior
("No re-implementar el fix una séptima vez"), esta sesión NO reaplicó el parche.
`list_pull_requests(state=open)` muestra ahora **6 PRs abiertos sin mergear**:
#313 (2026-09-25), #314 (2026-09-25), #315 (2026-09-26), #316 (2026-09-26,
contiene el fix + diagnóstico de causa raíz completo), #317 (2026-09-26, solo
diagnóstico) y **#318** (nuevo, 2026-09-27T00:11Z, "diagnóstico 2026-09-27 sesión
4" — el PR auto-creado para la sesión de diagnóstico anterior, también sin fix de
código). El contenido de `wiki/` de los 6 ya llegó a `main` vía el bot de
promoción; el fix de `scripts/ingest.py` sigue exclusivamente en la rama de #316.
**Sin acción de código en esta sesión.** Se reitera la recomendación: el usuario
debe mergear el PR #316 (o cualquiera de #313/#314/#315) y cerrar los 5 restantes
(#313/#314/#315 duplicados del fix, #317/#318 solo diagnóstico) para desbloquear
el fix de forma permanente y detener la acumulación de PRs huérfanos.

Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`): sin corridas nuevas
desde el run **#123** (2026-09-26T14:48:35Z–14:55:58Z, éxito, ~7m23s, 0 artículos
nuevos). Verificado vía `actions_list` (`total_count=123`, el run #123 sigue
siendo el más reciente) — consistente con que la próxima corrida diaria
programada (~15:00-15:40 UTC) aún no ha ocurrido al momento de esta sesión
(~08:10 UTC del 2026-09-27, mismo día calendario que la sesión anterior).
`sources/processed.json`: `_gdelt_windows` se mantiene en **82** (sin cambio).
Último artículo con contenido genuinamente nuevo sigue siendo del 2026-09-06
(run #103) — "Días sin artículos nuevos" se mantiene en **21** (mismo día
calendario, sin corrida nueva desde la última sesión). No hay evidencia de fallo
del job; es una espera normal dentro de la ventana entre corridas diarias.

`wiki/metrics.md` actualizado con estos hallazgos.

## 2026-09-27 16:12 UTC (routine automatizada — DIAGNÓSTICO, sesión 6)
`git fetch origin main` + `merge`: rama al día (`origin/main` ya estaba integrado
en `claude/modest-galileo-xcmmar`).
`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos ingestados) →
  se salta directo al diagnóstico avanzado, sin ingesta nueva en esta sesión.

**Bug de `mark_all_ingested()` — sigue sin fix en `main` (octava comprobación)**:
`grep urls_from_pending_ingest scripts/ingest.py` sigue sin encontrar el fix.
Siguiendo la instrucción explícita de la sesión anterior ("no re-implementar el
fix una octava vez"), esta sesión NO reaplicó el parche. `list_pull_requests`
(`state=open`) muestra ahora **7 PRs abiertos sin mergear**: #313, #314, #315,
#316 (fix completo + diagnóstico de causa raíz), #317, #318 y #319 (el nuevo,
auto-creado 2026-09-27T08:12Z para la sesión de diagnóstico 5). El push de esta
sesión probablemente generará un octavo PR (#320) por el mismo mecanismo — es un
efecto estructural de que cada sesión de Claude Code abre un PR para su propia
rama al finalizar, combinado con que `promote_wiki.yml` excluye `scripts/` de la
promoción directa. **Sin acción de código en esta sesión.** Se reitera: el
usuario debe mergear el PR #316 (o #313/#314/#315) y cerrar los 6 restantes
(#313-#315 duplicados, #317-#319 solo diagnóstico) para desbloquear el fix de
forma permanente y detener la acumulación de PRs huérfanos.

**Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`) — corrida diaria de
hoy CONFIRMADA vía `actions_list`**: run **#124** (id 36329626434,
2026-09-27T15:27:37Z–15:34:35Z, ~6m54s, `conclusion=success`). El paso "Fetch
artículos nuevos" corrió el ciclo real completo (~6m42s, no un fallo de
arranque), pero el paso "Commit artículos nuevos" completó en 0s **sin generar
ningún commit** — a diferencia de las corridas #122/#123, que sí produjeron un
commit `chore(sources): 0 artículos nuevos descargados` (porque `_gdelt_windows`
avanzaba). Esta vez ni siquiera `_gdelt_windows` cambió: se confirma en
`sources/processed.json` que sigue en **82** ventanas, idéntico a antes de la
corrida. Es decir, el fetch de hoy no generó ninguna ventana GDELT nueva ni
ningún artículo RSS nuevo — el primer caso de "commit totalmente vacío" desde
que se recuperó el job. Último artículo con contenido genuinamente nuevo sigue
siendo del 2026-09-06 — "Días sin artículos nuevos" se mantiene en **21**.

**Hallazgo nuevo (a investigar, sin código modificado esta sesión)**: al
inspeccionar el contenido de `_gdelt_windows` (no solo el conteo), se observa un
patrón sospechoso: decenas de entradas con el mismo inicio `20260618_...` pero
fin incrementando de a ~1 día (`20260618_20260624`, `20260618_20260626`,
`20260618_20260627`, `20260618_20260701`, `20260618_20260707`, ...,
`20260618_20260916`). En `fetch_gdelt_historical()` (`scripts/fetch_news.py`),
`end = min(config_end, datetime.utcnow() - timedelta(days=1))` se recalcula en
cada corrida usando "ayer" como tope; cuando `current` (el cursor de avance
trimestral) ya alcanzó el borde del presente, la ventana final del rango
`[current, end)` se vuelve muy angosta y su `window_key` cambia cada día (porque
`end` avanza ~1 día por corrida), así que nunca coincide con una ventana ya
marcada completa y se re-descarga desde cero cada vez, sin que `current` avance
más allá de ese punto de forma significativa. Esto podría explicar por qué el
backlog "se agotó" cerca del presente (82 ventanas, muchas de ellas
redundantes) en vez de seguir retrocediendo hacia 2015-2018 (que sigue con
cobertura escasa según `metrics.md`). **No se modificó `scripts/fetch_news.py`
esta sesión** — es solo una hipótesis a validar por una sesión de mantenimiento
futura o por el usuario, dado que cualquier fix de `scripts/` quedaría atrapado
en un PR sin mergear igual que el bug de `mark_all_ingested`.

## 2026-09-28 00:14 UTC (routine automatizada — DIAGNÓSTICO, sesión 7)
`git fetch origin main`: rama de trabajo (`claude/modest-galileo-kqd5pd`) ya
estaba al día con `main` (`b4e04ba`, mismo commit que la promoción de la sesión
6 anterior).
`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos
ingestados) → se salta directo al diagnóstico avanzado, sin ingesta nueva en
esta sesión.

**Bug de `mark_all_ingested()` — sigue sin fix en `main` (novena comprobación)**:
`grep -c urls_from_pending_ingest scripts/ingest.py` devuelve 0. Siguiendo la
instrucción explícita de las sesiones anteriores ("no re-implementar el fix"),
esta sesión NO reaplicó el parche. `list_pull_requests` (`state=open`) muestra
ahora **8 PRs abiertos sin mergear**: #313, #314, #315, #316 (fix completo +
diagnóstico de causa raíz), #317, #318, #319 y el nuevo #320 (auto-creado
2026-09-27T16:19Z para la sesión de diagnóstico 6, tampoco reintroduce el
fix). Ninguno de los 8 ha sido mergeado ni cerrado desde la última sesión.
**Sin acción de código en esta sesión.** Se reitera: el usuario debe mergear
el PR #316 (o #313/#314/#315) y cerrar los 7 restantes para desbloquear el fix
de forma permanente y detener la acumulación de PRs huérfanos — el push de
esta sesión probablemente generará un noveno PR (#321) por el mismo mecanismo
estructural ya documentado.

**Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`)**: sin corridas
nuevas desde el run **#124** (2026-09-27T15:27:37Z–15:34:35Z, éxito, "commit
vacío" — 0 artículos, 0 avance de ventanas). Verificado vía `actions_list`
(`total_count=124`, el run #124 sigue siendo el más reciente) — la corrida
diaria programada de hoy (~15:30 UTC del 2026-09-28) aún no ha ocurrido al
momento de esta sesión (~00:14 UTC). `sources/processed.json`: `_gdelt_windows`
se mantiene en **82** (sin cambio). Último artículo con contenido genuinamente
nuevo sigue siendo del 2026-09-06 — "Días sin artículos nuevos" sube a **22**.
La hipótesis del cursor de `fetch_gdelt_historical()` atascado cerca del
presente (documentada en la sesión 6) sigue sin validar; no se modificó
`scripts/fetch_news.py` esta sesión por el mismo motivo estructural (PRs sin
mergear).

`wiki/metrics.md` actualizado con estos hallazgos.

`wiki/metrics.md` actualizado con estos hallazgos.

## 2026-09-28 08:18 UTC (routine automatizada — DIAGNÓSTICO, sesión 8)
`git pull origin main`: se trajeron 3 commits nuevos desde la sesión anterior
(`ba7931c..ca28f1b`) — promociones automáticas de `wiki/` desde las ramas
`claude/modest-galileo-2ann9a`, `-xcmmar` y `-kqd5pd` (sesiones de diagnóstico
5, 6 y 7, sin contenido de ingesta nueva, solo actualizaciones de `metrics.md`
y `log.md`).

Dependencias de Python (`click`, `rich`, `trafilatura`, etc.) no estaban
instaladas en este contenedor — se instalaron vía `pip install -r
requirements.txt` antes de poder ejecutar `wiki_agro.py`.

`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos
descargados ya ingestados, 58 páginas de wiki) → se salta directo al
diagnóstico avanzado, sin ingesta nueva en esta sesión.

**Bug de `mark_all_ingested()` — sigue sin fix en `main` (décima
comprobación)**: `grep urls_from_pending_ingest scripts/ingest.py` no
encuentra coincidencias. Siguiendo la instrucción explícita dejada por la
sesión 7 ("No re-implementar el fix una décima vez — es un problema 100% de
merge humano pendiente, no técnico"), esta sesión **NO reaplicó el parche**.
`list_pull_requests` (`state=open`) muestra ahora **9 PRs abiertos sin
mergear**: #313, #314, #315, #316 (fix completo + diagnóstico de causa raíz),
#317, #318, #319, #320 y el nuevo #321 (auto-creado 2026-09-28T00:18Z para la
sesión de diagnóstico 7, tampoco reintroduce el fix). Ninguno de los 9 ha sido
mergeado ni cerrado desde la sesión anterior. **Sin acción de código en esta
sesión.** Se reitera: el usuario debe mergear el PR #316 (o #313/#314/#315) y
cerrar los 8 restantes para desbloquear el fix de forma permanente y detener
la acumulación de PRs huérfanos.

**Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`)**: sin corridas
nuevas desde el run **#124** (2026-09-27T15:27:37Z–15:34:35Z, éxito, "commit
vacío" — 0 artículos, 0 avance de ventanas). Verificado vía `actions_list`
(`total_count=124`, el run #124 sigue siendo el más reciente) — la corrida
diaria programada de hoy (~15:30 UTC del 2026-09-28) aún no ha ocurrido al
momento de esta sesión (~08:18 UTC). `sources/processed.json`:
`_gdelt_windows` se mantiene en **82** (sin cambio). Último artículo con
contenido genuinamente nuevo sigue siendo del 2026-09-06 — "Días sin
artículos nuevos" sube a **22**. La hipótesis del cursor de
`fetch_gdelt_historical()` atascado cerca del presente (documentada en la
sesión 6) sigue sin validar; no se modificó `scripts/fetch_news.py` esta
sesión por el mismo motivo estructural (PRs sin mergear).

Verificado de paso: el artículo `sources/articles/20260821_prensacom_news-
mozambique-...json` (Mozambique, fiebre aftosa) ya está correctamente
marcado `false_positive: true` desde la sesión del 2026-09-15 — no es un
falso positivo nuevo, no requiere acción.

`wiki/metrics.md` actualizado con estos hallazgos.

## 2026-09-28 16:15 UTC (routine automatizada — DIAGNÓSTICO, sesión 9)
`git pull origin main`: se trajo 1 commit nuevo desde la sesión anterior
(`ca28f1b..35e9937`) — promoción automática de `wiki/` desde la rama
`claude/modest-galileo-s0wggg` (sesión de diagnóstico 8, sin ingesta nueva,
solo actualización de `metrics.md`/`log.md`).

Dependencias de Python otra vez no persistían en este contenedor (mismo
patrón que la sesión 8) — reinstaladas vía `pip install -r requirements.txt`.

`python wiki_agro.py stats`: 0 pendientes de ingesta (57/57 artículos
descargados ya ingestados, 58 páginas de wiki) → diagnóstico avanzado, sin
ingesta nueva en esta sesión.

**Bug de `mark_all_ingested()` — sigue sin fix en `main` (undécima
comprobación)**: `grep -c urls_from_pending_ingest scripts/ingest.py` = 0.
Siguiendo la instrucción explícita de la sesión 8 ("No re-implementar el fix
una undécima vez"), esta sesión **NO reaplicó el parche**.
`list_pull_requests` (`state=open`) muestra ahora **10 PRs abiertos sin
mergear**: #313, #314, #315, #316 (fix completo + diagnóstico de causa raíz),
#317, #318, #319, #320, #321 y el nuevo #322 (auto-creado 2026-09-28T08:20Z
para la sesión de diagnóstico 8, tampoco reintroduce el fix). Ninguno fue
mergeado ni cerrado desde la sesión anterior. **Sin acción de código en esta
sesión.**

**Diagnóstico del fetch (GitHub Actions, `wiki_daily.yml`)**: sin corridas
nuevas desde el run **#124** (2026-09-27T15:27:37Z–15:34:35Z, éxito, "commit
vacío"). Verificado vía `actions_list` (`total_count=124` — sigue siendo el
mismo total que en la sesión 8, el run #124 sigue siendo el más reciente).
**Hallazgo nuevo**: el cron del workflow es `"0 11 * * *"` (11:00 UTC = 6:00
AM hora Panamá), pero las corridas reales de los últimos días se dispararon
con ~4.5h de retraso (~15:27-15:49 UTC) — un patrón de delay de GitHub
Actions ya observado. Esta sesión corre a las 16:15 UTC del 2026-09-28, **ya
más de 5 horas después del cron programado y más tarde que la ventana de
retraso habitual (~15:30-15:49 UTC)**, y aun así no hay corrida nueva para
hoy — a diferencia de las sesiones 4-8 (que corrían más temprano en el día,
~00:11-08:20 UTC, y por tanto razonablemente aún no veían la corrida
diferida). Esto podría indicar que el fetch diario dejó de dispararse hoy
(no solo de producir resultados), pero es un solo día de evidencia —
requiere confirmación en la próxima sesión antes de escalar como fallo
nuevo. `sources/processed.json`: `_gdelt_windows` se mantiene en **82** (sin
cambio, confirmado con lectura directa del JSON, no solo el conteo).
`sources/articles/`: 57 archivos, ninguno con fecha de descarga (mtime) de
hoy. Último artículo con contenido genuinamente nuevo sigue siendo del
2026-09-06 — "Días sin artículos nuevos" se mantiene en **22**.

`wiki/metrics.md` actualizado con estos hallazgos.

## 2026-09-29 (routine automatizada — DIAGNÓSTICO, sesión 10)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch (GitHub Actions): run #125 (2026-09-28 18:18-18:26 UTC, `schedule`, éxito, "0 artículos nuevos") — refuta la hipótesis de la sesión 9 de que el cron dejó de dispararse; solo llega con ~7h de retraso. Aún no hay corrida del 2026-09-29.
- Ventanas GDELT: 83 (+1). Artículos nuevos hoy: 0. Días sin artículos nuevos: 23 (último: 2026-09-06).
- Bug `mark_all_ingested()`: sin fix en `main`; PR #316 pendiente de merge humano. No reaplicado.

## 2026-09-29 (routine automatizada — DIAGNÓSTICO, sesión 11)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch (GitHub Actions): última corrida run #125 (2026-09-28 18:18 UTC, éxito, 0 artículos). Aún no hay corrida del 2026-09-29 (sesión a ~08:10 UTC, antes de la ventana habitual).
- Ventanas GDELT: 83 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 23 (último: 2026-09-06).
- Bug `mark_all_ingested()`: sin fix en `main`; PR #316 pendiente de merge humano. No reaplicado.

## 2026-09-29 (routine automatizada — DIAGNÓSTICO, sesión 12)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: sin corrida nueva desde run #125 (2026-09-28 18:18 UTC). A las ~16:15 UTC aún no hay corrida de hoy (ventana de retraso habitual hasta ~18:30 UTC). Ventanas GDELT: 83. Artículos nuevos hoy: 0. Días sin artículos nuevos: 23.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-09-30 (routine automatizada — DIAGNÓSTICO, sesión 13)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: run #126 (2026-09-29 16:41 UTC, éxito) sin commit en `sources/` (0 artículos). Ventanas GDELT: 83 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 24.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-09-30 (routine automatizada — DIAGNÓSTICO, sesión 14)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: sin corrida nueva desde run #126 (2026-09-29 16:41 UTC); aún no corre la del 2026-09-30 (dentro de la ventana habitual de retraso). Ventanas GDELT: 83. Artículos nuevos hoy: 0. Días sin artículos nuevos: 24.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-09-30 (routine automatizada — DIAGNÓSTICO, sesión 15)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: último run #126 (2026-09-29 16:41 UTC, éxito, 0 artículos); el de hoy aún no corre a las 16:10 UTC. Ventanas GDELT: 83. Artículos nuevos hoy: 0. Días sin artículos nuevos: 24.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-01 (routine automatizada — DIAGNÓSTICO, sesión 16)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: run #127 (2026-09-30 16:33 UTC, éxito) con 0 artículos. Ventanas GDELT: 84. Artículos nuevos hoy: 0. Días sin artículos nuevos: 25.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-01 (routine automatizada — DIAGNÓSTICO, sesión 17)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: sin runs nuevos desde #127 (2026-09-30 16:41 UTC, éxito, 0 artículos; último commit de `sources/`). Ventanas GDELT: 84 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 25 (último: 2026-09-06).
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-02 (routine automatizada — DIAGNÓSTICO, sesión 18)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: GitHub Actions corrió (2026-10-01 17:18 UTC, éxito, 0 artículos nuevos). Ventanas GDELT: 85 (84 → 85, GDELT responde). Artículos nuevos hoy: 0. Días sin artículos nuevos: 26 (último: 2026-09-06).
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-02 (routine automatizada — DIAGNÓSTICO, sesión 19)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: sin runs nuevos desde 2026-10-01 17:18 UTC (éxito, 0 artículos). Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 26 (último: 2026-09-06).
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-02 (routine automatizada — DIAGNÓSTICO, sesión 20)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: sin runs nuevos desde 2026-10-01 17:18 UTC (éxito, 0 artículos); el de hoy aún no aparece a las 16:13 UTC. Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 26 (último: 2026-09-06).
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-03 (routine automatizada — DIAGNÓSTICO, sesión 21)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: sin runs nuevos desde 2026-10-01 17:18 UTC (éxito, 0 artículos). Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 27 (último: 2026-09-06). Criterio de fallo del sistema (≥3 días sin artículos) sigue activo.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-03 (routine automatizada — DIAGNÓSTICO, sesión 22)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: run #129 (2026-10-02 16:24–16:30 UTC, `schedule`, éxito) no generó commit en `sources/` (0 artículos); sesiones 19-21 no lo habían registrado. Último commit de `sources/`: 2026-10-01 17:18 UTC. Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 27 (último: 2026-09-06). El fetch corre (no es fallo de Actions): el backlog de GDELT/RSS está agotado y el criterio de fallo (≥3 días sin artículos) sigue activo — requiere ampliar fuentes/rango.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-03 (routine automatizada — DIAGNÓSTICO, sesión 23)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: run #130 (2026-10-03 14:59-15:08 UTC, `schedule`, éxito) sin commit en `sources/` (0 artículos). Último commit de `sources/`: 2026-10-01 17:18 UTC. Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 27 (último: 2026-09-06). Fetch corre; backlog GDELT/RSS agotado — requiere ampliar fuentes/rango.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-04 (routine automatizada — DIAGNÓSTICO, sesión 24)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: último run #130 (2026-10-03 14:59 UTC, éxito, 0 artículos); el de hoy aún no corre a las 08:10 UTC. Último commit de `sources/`: 2026-10-01. Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 28 (último: 2026-09-06). Backlog GDELT/RSS agotado — requiere ampliar fuentes/rango.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-04 (routine automatizada — DIAGNÓSTICO, sesión 25)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: run #131 (2026-10-04 15:34 UTC, `schedule`, éxito) corrió pero 0 artículos; sin commit en `sources/` (último: 2026-10-01). Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 28. Backlog GDELT/RSS agotado — requiere ampliar fuentes/rango.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## 2026-10-05 (routine automatizada — DIAGNÓSTICO, sesión 26)

- `stats`: 57 descargados, 57 ingestados, 0 pendientes. Sin ingesta ni falsos positivos nuevos.
- Fetch: sin runs nuevos desde #131 (2026-10-04 15:34 UTC, éxito, 0 artículos); el de hoy aún no corre. Último commit de `sources/`: 2026-10-01 17:18 UTC. Ventanas GDELT: 85 (sin cambio). Artículos nuevos hoy: 0. Días sin artículos nuevos: 29 (último: 2026-09-06). Backlog GDELT/RSS agotado — requiere ampliar fuentes/rango.
- Bug `mark_all_ingested()`: PR #316 pendiente de merge humano; no reaplicado.

## [2026-10-05] diagnostico | Sesión 27 (08:14 UTC)
- 0 pendientes (57/57). Sin artículos nuevos hoy ni commits en `sources/` desde 2026-10-01. Ventanas GDELT: 85. Sin falsos positivos. Sin cambios de estado vs. sesión 26.

## [2026-10-05] diagnóstico | sesión 28 (16:14 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch de hoy aún no corre (último #131, 2026-10-04, 0 artículos). Ventanas GDELT: 85. Artículos nuevos hoy: 0.

## [2026-10-06] diagnóstico | sesión 29 (00:10 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: run #132 (2026-10-05 19:27 UTC, éxito) trajo 0 artículos; el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 30. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-06] diagnóstico | sesión 30 (08:11 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #132 (2026-10-05, éxito, 0 artículos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 30. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-06] diagnóstico | sesión 31 (16:17 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #132 (2026-10-05, éxito, 0 artículos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 30. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-07] diagnóstico | sesión 32 (00:11 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #133 (2026-10-06 16:59 UTC, éxito, 0 artículos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 31. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-07] diagnóstico | sesión 33 (08:11 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #133 (2026-10-06 16:59 UTC, éxito, 0 artículos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 31. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-07] diagnóstico | sesión 34 (16:12 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #133 (2026-10-06 16:59 UTC, éxito, 0 artículos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 31. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-08] diagnóstico | sesión 35 (00:10 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #134 (2026-10-07 17:36 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 32. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-08] diagnóstico | sesión 36 (08:10 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #134 (2026-10-07 17:36 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 32. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-08] diagnóstico | sesión 37 (16:11 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #134 (2026-10-07 17:36 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 32. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-09] diagnóstico | sesión 38 (00:10 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #135 (2026-10-08 17:39 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 33. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-09] diagnóstico | sesión 39 (08:13 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #135 (2026-10-08 17:39 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 33. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-09] diagnóstico | sesión 40 (16:16 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #135 (2026-10-08 17:39 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 33. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-10] diagnóstico | sesión 41 (00:11 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #136 (2026-10-09 17:14 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 34. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-10] diagnóstico | sesión 42
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #136 (2026-10-09 17:14 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 34. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-10] diagnóstico | sesión 43 (16:11 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: run #137 (2026-10-10 16:02 UTC, éxito, 0 artículos nuevos). Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 34. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-11] diagnóstico | sesión 44 (00:10 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #137 (2026-10-10 16:02 UTC, éxito, 0 artículos nuevos); el de hoy aún no corre. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Días sin artículos nuevos: 35. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-11] diagnóstico | sesión 45
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: sin cambios desde la sesión 44 (último run #137, 2026-10-10 16:02 UTC, éxito, 0 artículos nuevos). Ventanas GDELT: 85 (≥45: rango agotado, no bloqueo). Sin commits en `sources/` desde 2026-10-01. Artículos nuevos hoy: 0. Días sin artículos nuevos: 35. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-11] diagnóstico | sesión 46 (16:10 UTC)
- Pendientes: 0 (57/57). Sin ingesta, sin falsos positivos.
- Fetch: último run #137 (2026-10-10 16:02 UTC, éxito, 0 artículos nuevos); el de hoy aún no figura en Actions. Ventanas GDELT: 85 (≥45: rango agotado, no bloqueo). Artículos nuevos hoy: 0. Días sin artículos nuevos: 35. Backlog agotado — requiere ampliar fuentes/rango.

## [2026-10-12] ingest | sesión 47 (00:11 UTC)
- Ingestados 2 artículos (ambos MIDA, 100% agro Panamá, sin falsos positivos; solo extracto disponible, `full_text` nulo):
  - `summaries/20250527_midagobpa_microorganismos-eficientes-chiriqui.md` → topics: tecnologia_innovacion, chirique; entity: mida.
  - `summaries/20260225_midagobpa_personeria-juridica-productores-atalaya.md` → topics: seguridad_alimentaria; entity: mida.
- Marcados con `mark-ingested` por URL explícita (no `mark-all-ingested`, por el bug conocido de marcado incorrecto).
- BUG: `scripts/ingest.py::mark_ingested` falla con `AttributeError: 'list' object has no attribute 'get'` porque itera la clave `_gdelt_windows` (lista) de `processed.json`. Se marcaron las 2 URLs editando `sources/processed.json` directamente. Fix pendiente en `scripts/` (requiere merge humano: `promote_wiki.yml` excluye `scripts/`): saltar claves cuyo valor no sea dict.
- Artículos nuevos hoy en `sources/articles/`: 0 (último commit en sources: 2026-10-11 16:34 UTC, 2 artículos MIDA). Run de fetch de hoy aún no corre. Pendientes: 0 (59/59).

## [2026-10-12] diagnóstico | sesión 48 (08:16 UTC)
- Pendientes: 0 (59/59). Sin ingesta, sin falsos positivos.
- Fetch: último run #138 (2026-10-11 16:27 UTC, éxito, 2 artículos MIDA); el de hoy aún no corre. Ventanas GDELT: 85 (rango agotado, no bloqueo). Artículos nuevos hoy: 0. Bug de `mark_ingested` aún sin fix.

## [2026-10-12] diagnóstico | sesión 49 (16:20 UTC)
- Pendientes: 0 (59/59). Sin ingesta, sin falsos positivos.
- Fetch: último run #138 (2026-10-11 16:27 UTC, éxito); el de hoy aún no corre a las 16:20 UTC. Ventanas GDELT: 85. Artículos nuevos hoy: 0. Bug de `mark_ingested` aún sin fix.

## [2026-10-13] ingest | sesión 50
- Ingestados 5 artículos MIDA (100% agro Panamá, sin falsos positivos; solo extracto, `full_text` nulo):
  - `summaries/20260710_midagobpa_guandu-morado-veraguas-venta-cosecha.md` → topics: precios_mercados; entity: mida.
  - `summaries/20260106_midagobpa_mida-cocle-produccion-arroz-ciclo-2025.md` → topics: arroz; entity: mida.
  - `summaries/20260612_midagobpa_arroz-con-peces-panama-este.md` → topics: arroz, tecnologia_innovacion; entity: mida.
  - `summaries/20250811_midagobpa_mida-acp-produccion-agricola-cocle.md` → topics: agua_riego; entity: mida.
  - `summaries/20240930_midagobpa_cafe-panama-oeste-zafra-2025.md` → topics: cafe_cacao; entity: mida.
- Marcados editando `sources/processed.json` (bug `mark_ingested`/`_gdelt_windows` persiste; `mark-all-ingested` no usado). Pendientes: 1 (el 6º del lote, fuera del límite de 5), a procesar en la próxima sesión.
- Entorno: faltaban dependencias Python (`pip install -r requirements.txt`).

## [2026-10-13] ingest | sesión 51
- Ingestado 1 artículo MIDA (100% agro Panamá, sin falsos positivos; solo extracto):
  - `summaries/20211001_midagobpa_cafe-panama-crecimiento-buen-sabor.md` → topic: cafe_cacao; entity: mida.
- Pendientes tras la sesión: 0. Fetch: sin artículos nuevos adicionales hoy. Entorno: se reinstalaron dependencias (`pip install -r requirements.txt`).

## 2026-10-13 08:11
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-10-13 16:20
DIAGNÓSTICO (sesión 52): Pendientes 0 (65/65). Sin falsos positivos. Último fetch #139 (2026-10-12 20:03 UTC, éxito); el de hoy aún no corre a las 16:20 UTC. Artículos nuevos hoy: 0. Ventanas GDELT: 86. Sin ingesta.

## [2026-10-14] ingest | sesión 53
- Ingestado 1 artículo MIDA (100% agro Panamá, sin falsos positivos; solo extracto):
  - `summaries/20230116_midagobpa_mida-informe-siembra-arroz-2023.md` → topic: arroz; entity: mida.
- Pendientes tras la sesión: 0. Artículos nuevos hoy en `sources/`: 0 (el pull trajo el artículo de 2023-01-16 del fetch previo). Entorno: se reinstalaron dependencias (`pip install -r requirements.txt`).

## 2026-10-14 00:11
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-10-14 08:15 — Diagnóstico (sesión 54)
- Pendientes: 0 (66/66 ingestados). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy (2026-10-14) en `sources/articles/`: 0. Último commit de fetch: 2026-10-13 17:57 UTC (1 artículo, ya ingestado). El fetch de hoy (~16:00 UTC) aún no corre.
- Ventanas GDELT: 86. Bug `mark_ingested` sigue sin fix. Entorno: `pip install click` / `-r requirements.txt` necesario al inicio.

## 2026-10-14 16:15
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## [2026-10-14 16:15] ingest | sesión 55
- Ingestado 1 artículo MIDA (100% agro Panamá, sin falsos positivos; solo extracto): `summaries/20250619_midagobpa_asesoria-mida-exito-arrocero-lozada-chiriqui.md` → topics: arroz, chirique; entity: mida.
- Pendientes: 0 (67/67). Artículos nuevos hoy: 1 (fetch GitHub Actions 2026-10-14 15:44 UTC, OK). Ventanas GDELT: 86. Entorno: dependencias instaladas con `/usr/bin/python3` (el `python` por defecto no ve los paquetes).

## 2026-10-15 — Diagnóstico (sesión 56)
- Pendientes: 0 (67/67 ingestados). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy (2026-10-15) en `sources/articles/`: 0. Último fetch de Actions: run #141 (2026-10-14 15:38 UTC, success, 1 artículo, ya ingestado). El fetch de hoy aún no corre.
- Ventanas GDELT: 86 (>45, rango de fechas agotado; sin cambios). Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-15 — Diagnóstico (sesión 57, 08:15 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-14 15:44 UTC (fetch OK); el fetch de hoy aún no corre (~16:00 UTC). Ventanas GDELT: 86 (>45, rango agotado, sin cambios). Entorno: usar `/usr/bin/python3` tras `pip install -r requirements.txt`.

## 2026-10-15 — Diagnóstico (sesión 58, 16:16 UTC)
- Pendientes: 0 (67/67 ingestados). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy (2026-10-15): 0. El fetch de Actions SÍ corrió hoy (commit `chore(sources): 0 artículos nuevos descargados`, 15:32 UTC): funciona, pero no encontró contenido nuevo.
- Ventanas GDELT: 87 (>45, rango de fechas agotado). Entorno: `python3 -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-16 — Diagnóstico (sesión 59, 00:10 UTC)
- Pendientes: 0 (67/67 ingestados). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy (2026-10-16): 0. Último fetch de Actions: 2026-10-15 15:32 UTC (0 artículos nuevos); el de hoy corre ~16:00 UTC.
- Ventanas GDELT: 87 (>45, rango agotado). Entorno: `pip install -r requirements.txt` necesario al inicio.

## 2026-10-16 — Diagnóstico (sesión 60, 08:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último fetch de Actions: 2026-10-15 15:32 UTC (0 nuevos); último fetch con artículos: 2026-10-14. 2 días consecutivos sin nuevos artículos (alerta a los 3). El fetch de hoy corre ~16:00 UTC.
- Ventanas GDELT: 87 (>45, rango agotado). Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-16 — Diagnóstico (sesión 61, 16:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-15 15:32 UTC (0 nuevos); el fetch de hoy (~16:00 UTC) aún no llega a `origin/main`. 2 días consecutivos sin nuevos artículos (alerta a los 3).
- Ventanas GDELT: 87 (>45, rango agotado).

## 2026-10-17 — Diagnóstico (sesión 62, 00:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Run #143 de Actions (2026-10-16, éxito) no generó commit en `sources/`. Último con artículos: 2026-10-14 → 3 días sin nuevos: alerta del sistema activada.
- Ventanas GDELT: 87 (>45, rango agotado); fuentes RSS activas sin contenido nuevo. Entorno: usar `/usr/bin/python3` tras `pip install -r requirements.txt`.

## 2026-10-17 — Diagnóstico (sesión 63, 08:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Sin corridas nuevas de Actions desde run #143 (2026-10-16, éxito, 0 artículos); el fetch de hoy (~15-16 UTC) aún no corre. Último con artículos: 2026-10-14 → 3 días sin nuevos (alerta activa).
- Ventanas GDELT: 87 (>45, rango agotado); RSS sin contenido nuevo. Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-17 — Diagnóstico (sesión 64, 16:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. El fetch de Actions de hoy corrió (commit en `sources/` 2026-10-17 14:06 UTC, 0 artículos). Último con artículos: 2026-10-14 → 3 días sin nuevos (alerta activa).
- Ventanas GDELT: 87 (>45, rango agotado); RSS sin contenido nuevo. Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-18 — Diagnóstico (sesión 65, 00:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último fetch de Actions con commit: 2026-10-17 14:06 UTC (0 artículos). Último con artículos: 2026-10-14 → 4 días sin nuevos (alerta activa).
- Ventanas GDELT: 88 (>45, rango agotado); RSS (IICA, La Prensa) sin contenido nuevo. Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-18 — Diagnóstico (sesión 66, 08:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-17 14:06 UTC (0 artículos); el fetch de hoy aún no corre. Último con artículos: 2026-10-14 → 4 días sin nuevos (alerta activa).
- Ventanas GDELT: 88 (>45, rango agotado); RSS (IICA, La Prensa) sin contenido nuevo. Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-18 — Diagnóstico (sesión 67, 16:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-17 14:06 UTC (0 artículos); sin commit de Actions hoy a las 16:10 UTC. Último con artículos: 2026-10-14 → 4 días sin nuevos (alerta activa).
- Ventanas GDELT: 88 (>45, rango agotado); RSS (IICA, La Prensa) sin contenido nuevo. Entorno: `python3 -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-19 — Diagnóstico (sesión 68, 08:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-17 14:06 UTC (0 artículos); no hubo commit de Actions el 2026-10-18. Último con artículos: 2026-10-14 → 5 días sin nuevos (alerta activa).
- Ventanas GDELT: 88 (>45, rango agotado); RSS (IICA, La Prensa) sin contenido nuevo. Requiere ampliar fuentes/rango de fetch. Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-19 — Diagnóstico (sesión 69, 16:10 UTC)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0 (los 2 JSON con mtime de hoy provienen del `git pull`, ya ingestados). Último commit en `sources/`: 2026-10-17 14:06 UTC (0 artículos); sin commits de Actions el 18 ni el 19. Último con artículos: 2026-10-14 → 5 días sin nuevos (alerta activa).
- Ventanas GDELT: 88 (>45, rango agotado); RSS (IICA, La Prensa) sin contenido nuevo. Requiere ampliar fuentes/rango de fetch. Entorno: `python3 -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-20 — Diagnóstico (sesión 70)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-19 17:21 UTC (0 artículos; GitHub Actions corrió pero no halló contenido nuevo). Último con artículos: 2026-10-14 → 6 días sin nuevos (alerta activa).
- Ventanas GDELT: 89 (>45, rango agotado); RSS (IICA, La Prensa) sin contenido nuevo. Requiere ampliar fuentes/rango de fetch. Entorno: `python -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-20 — Diagnóstico (sesión 71)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-19 17:21 UTC (0 artículos); sin commit de Actions hoy a las 08:10 UTC. Último con artículos: 2026-10-14 → 6 días sin nuevos (alerta activa).
- Ventanas GDELT: 89 (>45, rango agotado); RSS sin contenido nuevo. Sin cambios respecto a la sesión 70.

## 2026-10-20 — Diagnóstico (sesión 72)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-19 17:21 UTC (0 artículos); sin commit de Actions hoy. Último con artículos: 2026-10-14 → 6 días sin nuevos (alerta activa).
- Ventanas GDELT: 89 (>45, rango agotado); RSS sin contenido nuevo. Sin cambios respecto a la sesión 71. Entorno: `python3 -m pip install -r requirements.txt` necesario al inicio.

## 2026-10-21 — Diagnóstico (sesión 73)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-19 17:21 UTC (0 artículos); sin commit de Actions desde entonces. Último con artículos: 2026-10-14 → 7 días sin nuevos (alerta activa).
- Ventanas GDELT: 89 (>45, rango agotado); RSS sin contenido nuevo. Sin cambios respecto a la sesión 72.

## 2026-10-21 — Diagnóstico (sesión 74)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: 2026-10-19 17:21 UTC (0 artículos); sin commit de Actions desde entonces. Último con artículos: 2026-10-14 → 7 días sin nuevos (alerta activa).
- Ventanas GDELT: 89 (>45, rango agotado); RSS sin contenido nuevo. Sin cambios respecto a la sesión 73.

## 2026-10-21 — Diagnóstico (sesión 75)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. GitHub Actions corrió hoy (commit `aeef88f`, 15:51 UTC, 0 artículos). Último con artículos: 2026-10-14 → 7 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo.

## 2026-10-22 — Diagnóstico (sesión 76)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `aeef88f` (2026-10-21 15:51 UTC, 0 artículos); Actions aún no corrió hoy (sesión a las 00:10 UTC). Último con artículos: 2026-10-14 → 8 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-22 — Diagnóstico (sesión 77)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `aeef88f` (2026-10-21 15:51 UTC, 0 artículos); Actions aún no corrió hoy (sesión a las 08:10 UTC). Último con artículos: 2026-10-14 → 8 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-22 — Diagnóstico (sesión 78)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `aeef88f` (2026-10-21 15:51 UTC). Actions no commiteó hoy aunque ya pasó la ventana habitual (~15:30 UTC; sesión 16:10 UTC) → posible retraso o fallo del workflow. Último con artículos: 2026-10-14 → 8 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-23 — Diagnóstico (sesión 79)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Actions no commiteó el 2026-10-22 (último `aeef88f`, 2026-10-21 15:51 UTC); sesión 00:10 UTC del 23, antes de la ventana habitual. Último con artículos: 2026-10-14 → 9 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-23 — Diagnóstico (sesión 80)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `aeef88f` (2026-10-21 15:51 UTC); Actions no commiteó el 22 y aún no el 23 (sesión 08:10 UTC, antes de la ventana habitual). Último con artículos: 2026-10-14 → 9 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-23 — Diagnóstico (sesión 81)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `aeef88f` (2026-10-21 15:51 UTC); Actions no commiteó el 22 ni el 23 pasada la ventana habitual (~15:30 UTC) — revisar el workflow. Último con artículos: 2026-10-14 → 9 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-24 — Diagnóstico (sesión 82)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `aeef88f` (2026-10-21 15:51 UTC); Actions no commiteó el 22 ni el 23 — revisar el workflow. Último con artículos: 2026-10-14 → 10 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-24 — Diagnóstico (sesión 83)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `aeef88f` (2026-10-21 15:51 UTC); Actions no commiteó el 22, el 23 ni aún el 24 (sesión 08:10 UTC, antes de la ventana habitual). Último con artículos: 2026-10-14 → 10 días sin nuevos (alerta activa).
- Ventanas GDELT: 90 (>45, rango agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-24 — Diagnóstico (sesión 84)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. GitHub Actions corrió hoy: commit `21fa398` (2026-10-24 14:16 UTC, 0 artículos nuevos); sin commits el 22 y 23. Último con artículos: 2026-10-14 → 10 días sin nuevos (alerta activa).
- Ventanas GDELT: 91 (+1; >45, rango base agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-25 — Diagnóstico (sesión 85)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `21fa398` (2026-10-24 14:16 UTC, 0 artículos nuevos); Actions aún no corre hoy (sesión 00:10 UTC). Último con artículos: 2026-10-14 → 11 días sin nuevos (alerta activa).
- Ventanas GDELT: 91 (>45, rango base agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-25 — Diagnóstico (sesión 86)
- Pendientes: 0 (67/67). Sin ingesta ni falsos positivos.
- Artículos nuevos hoy: 0. Último commit en `sources/`: `21fa398` (2026-10-24 14:16 UTC, 0 artículos nuevos); Actions aún no corre hoy (sesión 08:10 UTC). Último con artículos: 2026-10-14 → 11 días sin nuevos (alerta activa).
- Ventanas GDELT: 91 (>45, rango base agotado); RSS sin contenido nuevo. Requiere expansión del rango/fuentes.

## 2026-10-25 16:11
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-10-25 — Ingesta + diagnóstico (sesión 87)
- Ingestado 1 artículo (0 falsos positivos): MIDA, 2023-11-22, "Avanza la cosecha de arroz en Chiriquí" (19,313 ha sembradas; `full_text` nulo, solo extracto). Resumen: `summaries/20231122_midagobpa_avanza-cosecha-arroz-chiriqui.md`. Actualizados: `topics/arroz.md`, `topics/chirique.md`. `index.md` actualizado.
- Pendientes: 0 (68/68). GitHub Actions corrió hoy: commit `5d06dcf` (2026-10-25 14:48 UTC, 1 artículo nuevo) — fin de la racha de 11 días sin nuevos. Ventanas GDELT: 92 (>45, rango base agotado).

## 2026-10-26 — Diagnóstico (sesión 88, 00:10 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25 14:48 UTC, 1 artículo nuevo); Actions aún no corre hoy (ventana ~14-16 UTC). Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-26 — Diagnóstico (sesión 89, 08:10 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25 14:48 UTC, 1 artículo nuevo); Actions aún no corre hoy (ventana ~14-16 UTC). Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-26 — Diagnóstico (sesión 90, 16:14 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25 14:48 UTC); Actions sin commit hoy a las 16:14 UTC (posible corrida de 0 artículos o retraso). Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-27 — Diagnóstico (sesión 91, 00:10 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25 14:48 UTC); sin commit de Actions el 2026-10-26 (días sin nuevos: 2). Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-27 — Diagnóstico (sesión 92, 08:10 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25 14:48 UTC); sin commit de Actions el 2026-10-26 y aún no corre hoy (ventana ~14-16 UTC). Días sin nuevos: 2. Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-27 — Diagnóstico (sesión 93, 16:12 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Actions run #154 (schedule) corrió hoy 16:06-16:13 UTC con éxito, sin commit en `sources/` (0 artículos). Último commit con artículos: `5d06dcf` (2026-10-25). Días sin nuevos: 2. Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-28 — Diagnóstico (sesión 94, 00:10 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25); Actions run #154 (10-27) sin artículos. Días sin nuevos: 3 (umbral de falla alcanzado). Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo. Requiere expandir el rango/fuentes de fetch.

## 2026-10-28 — Diagnóstico (sesión 95, 08:10 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25); Actions run #154 (10-27) sin artículos; run del 10-28 aún no corre. Días sin nuevos: 3 (umbral de falla). Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-28 — Diagnóstico (sesión 96, 16:10 UTC)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último commit en `sources/`: `5d06dcf` (2026-10-25); Actions run #154 (10-27) sin artículos; run del 10-28 aún no corre. Días sin nuevos: 3 (umbral de falla). Ventanas GDELT: 92 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-10-29 — Diagnóstico (sesión 97)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Fetch de Actions corrió el 10-28 17:00 UTC (`eb2531a`, 0 artículos). Último commit con artículos: `5d06dcf` (2026-10-25). Días sin nuevos: 4 (umbral de falla superado). Ventanas GDELT: 93 (>45, rango base agotado); RSS sin contenido nuevo. Requiere expandir rango/fuentes de fetch.

## 2026-10-29 — Diagnóstico (sesión 98)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Sin cambios respecto a la sesión 97: último fetch de Actions `eb2531a` (2026-10-28 17:00 UTC, 0 artículos); último commit con artículos `5d06dcf` (2026-10-25). Días sin nuevos: 4 (umbral de falla superado). Ventanas GDELT: 93 (>45, rango base agotado); RSS sin contenido nuevo. Acción pendiente: expandir rango/fuentes de fetch.

## 2026-10-29 — Diagnóstico (sesión 99)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Sin cambios respecto a la sesión 98: último fetch de Actions `eb2531a` (2026-10-28 17:00 UTC, 0 artículos); último commit con artículos `5d06dcf` (2026-10-25). Días sin nuevos: 4 (umbral de falla superado). Ventanas GDELT: 93 (>45, rango base agotado); RSS sin contenido nuevo. Pendiente: expandir rango/fuentes de fetch.

## 2026-10-30 — Diagnóstico (sesión 100)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Fetch de Actions corrió el 10-29 17:19 UTC (`a7cb614`, 0 artículos). Último commit con artículos: `5d06dcf` (2026-10-25). Días sin nuevos: 5 (umbral de falla superado). Ventanas GDELT: 94 (>45, rango base agotado); RSS sin contenido nuevo. Pendiente: expandir rango/fuentes de fetch.

## 2026-10-30 — Diagnóstico (sesión 101)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Sin cambios respecto a la sesión 100: último fetch de Actions `a7cb614` (2026-10-29 17:19 UTC, 0 artículos); último commit con artículos `5d06dcf` (2026-10-25). Días sin nuevos: 5 (umbral de falla superado). Ventanas GDELT: 94 (>45, rango base agotado). Acción requerida: expandir rango/fuentes de fetch.

## 2026-10-30 — Diagnóstico (sesión 102)
- Pendientes: 0 (68/68). Artículos nuevos hoy (2026-10-30): 0. Sin cambios desde la sesión 101: último fetch de Actions `a7cb614` (2026-10-29 17:19 UTC, 0 artículos); último commit con artículos `5d06dcf` (2026-10-25). Días sin nuevos: 5 (umbral de falla superado). Ventanas GDELT: 94 (>45, rango base agotado); RSS sin contenido nuevo. Pendiente: expandir rango/fuentes de fetch.

## 2026-10-31 — Diagnóstico (sesión 103)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Último fetch de Actions `a7cb614` (2026-10-29 17:19 UTC, 0 artículos); último commit con artículos `5d06dcf` (2026-10-25). Días sin nuevos: 6 (umbral de falla superado). Ventanas GDELT: 94 (>45, rango base agotado); RSS sin contenido nuevo. Requiere expandir rango/fuentes de fetch.

## 2026-10-31 — Diagnóstico (sesión 104)
- Pendientes: 0 (68/68). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Sin cambios desde la sesión 103: último fetch de Actions `a7cb614` (2026-10-29), último commit con artículos `5d06dcf` (2026-10-25). Días sin nuevos: 6 (umbral de falla superado). Ventanas GDELT: 94 (>45). Requiere expandir rango/fuentes de fetch.

## 2026-10-31 16:10
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-10-31 — Ingesta + diagnóstico (sesión 105)
- Ingestado 1 artículo (0 falsos positivos): MIDA, 2026-09-21, "Ají trompito: la producción que impulsa la economía de un productor en Panamá Este" (Tortí, Panamá Este; `full_text` nulo, solo extracto). Resumen: `summaries/20260921_midagobpa_aji-trompito-panama-este.md`. Actualizados: `topics/hortalizas.md`, `entities/mida.md`. `index.md` actualizado.
- Pendientes: 0 (69/69). Llegó 1 artículo nuevo vía Actions (commit `7212939`, "1 artículos nuevos descargados") — fin de la racha sin nuevos. Ventanas GDELT: 94.

## 2026-11-01 — Diagnóstico (sesión 106)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último fetch con artículos `7212939` (2026-10-31). Días sin nuevos: 0 (<3, sin falla). Ventanas GDELT: 94 (>45, rango base agotado); RSS sin contenido nuevo. Pendiente: expandir rango/fuentes de fetch.

## 2026-11-01 — Diagnóstico (sesión 107)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin Actions nuevo desde `7212939` (2026-10-31 16:00 UTC). Días sin nuevos: 0 (<3, sin falla). Ventanas GDELT: 94 (>45, rango base agotado). Pendiente: expandir rango/fuentes de fetch.

## 2026-11-01 — Diagnóstico (sesión 108)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin Actions nuevo con artículos desde `7212939` (2026-10-31 16:00 UTC). Días sin nuevos: 0 (<3, sin falla). Ventanas GDELT: 94 (>45, rango base agotado). Pendiente: expandir rango/fuentes de fetch.

## 2026-11-02 — Diagnóstico (sesión 109)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; Actions corrió `b6385b5` (2026-11-01 17:04 UTC, 0 artículos); último con artículos `7212939` (2026-10-31). Días sin nuevos: 1-2 (falla al llegar a 3). Ventanas GDELT: 94 (>45, rango base agotado). Pendiente: expandir rango/fuentes de fetch.

## 2026-11-02 — Diagnóstico (sesión 110)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin Actions nuevo desde `b6385b5` (2026-11-01 17:04 UTC, 0 artículos); último con artículos `7212939` (2026-10-31). Días sin nuevos: 1-2 (falla a los 3). Ventanas GDELT: 94 (>45, rango base agotado). Pendiente: expandir rango/fuentes de fetch.

## 2026-11-02 — Diagnóstico (sesión 111)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions `b6385b5` (2026-11-01 17:04 UTC, 0 artículos); último con artículos `7212939` (2026-10-31). Días sin nuevos: 1-2 (falla a los 3). Ventanas GDELT: 96 (>45, rango base agotado). Pendiente: expandir rango/fuentes de fetch.

## 2026-11-03 — Diagnóstico (sesión 112)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions `c4a3bee` (2026-11-02 20:41 UTC, 0 artículos); último con artículos `7212939` (2026-10-31). Días sin nuevos: 2-3 (falla a los 3). Ventanas GDELT: 97 (>45, rango base agotado). Pendiente: expandir el rango de fechas/fuentes del fetch.

## 2026-11-03 — Diagnóstico (sesión 113)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions `c4a3bee` (2026-11-02 20:41 UTC, 0 artículos); último con artículos `7212939` (2026-10-31). Días sin nuevos: 2-3 (falla a los 3). Ventanas GDELT: 97 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-11-03 — Diagnóstico (sesión 114)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions `c4a3bee` (2026-11-02 20:41 UTC, 0 artículos); último con artículos `7212939` (2026-10-31). Días sin nuevos: 2-3 (falla a los 3). Ventanas GDELT: 97 (>45, rango base agotado); RSS sin contenido nuevo.

## 2026-11-04 — Diagnóstico (sesión 115)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy (2026-11-04): 0. Sin commit de Actions desde `c4a3bee` (2026-11-02 20:41 UTC, 0 artículos); último con artículos `7212939` (2026-10-31). **Días sin nuevos: 4 → umbral de falla (3 días consecutivos) SUPERADO.** Ventanas GDELT: 97 (>45, rango base agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-04 — Diagnóstico (sesión 116)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin Actions con artículos desde 2026-10-31. Días sin nuevos: 4 (umbral de falla superado, persiste). Ventanas GDELT: 97 (>45, rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-04 — Diagnóstico (sesión 117)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin Actions con artículos desde 2026-10-31 (último commit de Actions c4a3bee, 2026-11-02, 0 artículos). Días sin nuevos: 4 (umbral de falla superado, persiste). Ventanas GDELT: 97 (>45, rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-05 — Diagnóstico (sesión 118)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; Actions corrió (08d2255, 2026-11-04, 0 artículos) pero sin artículos desde 2026-10-31. Días sin nuevos: 5 (umbral de falla superado, persiste). Ventanas GDELT: 98 (>45, rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-05 — Diagnóstico (sesión 119)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions 08d2255 (2026-11-04, 0 artículos); sin artículos desde 2026-10-31. Días sin nuevos: 5 (umbral de falla superado, persiste). Ventanas GDELT: 98 (>45, rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-05 — Diagnóstico (sesión 120)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions 08d2255 (2026-11-04, 0 artículos); sin artículos desde 2026-10-31. Días sin nuevos: 5 (umbral de falla superado, persiste). Ventanas GDELT: 98 (>45, rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-06 — Diagnóstico (sesión 121)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions 08d2255 (2026-11-04, 0 artículos); sin artículos desde 2026-10-31. Días sin nuevos: 6 (umbral de falla superado, persiste). Ventanas GDELT: 98 (>45, rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-06 — Diagnóstico (sesión 122)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions 08d2255 (2026-11-04, 0 artículos); sin artículos desde 2026-10-31. Días sin nuevos: 6 (umbral de falla superado, persiste). Ventanas GDELT: 98 (>45, rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-06 — Diagnóstico (sesión 123)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions 08d2255 (2026-11-04, 0 artículos); sin artículos desde 2026-10-31. Días sin nuevos: 6 (umbral de falla superado). GDELT: 98 ventanas (rango agotado). Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-07 — Diagnóstico (sesión 124)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último Actions 08d2255 (2026-11-04, 0 artículos); sin artículos desde 2026-10-31. Días sin nuevos: 7 (umbral de falla superado, persiste). GDELT: 98 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-07 — Diagnóstico (sesión 125)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31. Días sin nuevos: 7 (umbral de falla superado, persiste). GDELT: 98 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-07 — Diagnóstico (sesión 126)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31. Días sin nuevos: 7 (umbral de falla superado, persiste). GDELT: 98 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-08 — Diagnóstico (sesión 127)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31. Días sin nuevos: 8 (umbral de falla superado, persiste). GDELT: 98 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-08 — Diagnóstico (sesión 128)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31 (último fetch de Actions 2026-11-04, 0 artículos). Días sin nuevos: 8 (umbral de falla superado, persiste). GDELT: 98 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-08 — Diagnóstico (sesión 129)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31 (último fetch de Actions 2026-11-04, 0 artículos). Días sin nuevos: 8 (umbral de falla superado, persiste). GDELT: 98 ventanas (rango agotado); RSS sin contenido nuevo. Nota técnica: `python` apunta a 3.11 sin dependencias; se instalaron con `python -m pip install -r requirements.txt`. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-09 — Diagnóstico (sesión 130)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy (2026-11-09): 0; último commit de Actions `ba49ce6` (2026-11-08, 0 artículos), último con artículos 2026-10-31. **Días sin nuevos: 9 → umbral de falla SUPERADO (persiste).** Ventanas GDELT: 99 en processed.json (>45, rango base agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-09 — Diagnóstico (sesión 131)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31 (último fetch de Actions 2026-11-08, 0 artículos). Días sin nuevos: 9 (umbral de falla superado, persiste). GDELT: 99 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-09 — Diagnóstico (sesión 132)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31 (último fetch de Actions 2026-11-08, 0 artículos). Días sin nuevos: 9 (umbral de falla superado, persiste). GDELT: 99 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch. Nota: el entorno requirió `pip install -r requirements.txt` (faltaba `click`).

## 2026-11-10 — Diagnóstico (sesión 133)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; sin artículos desde 2026-10-31 (último fetch de Actions 2026-11-09, 0 artículos). Días sin nuevos: 10 (umbral de falla superado, persiste). GDELT: 100 ventanas (rango agotado); RSS sin contenido nuevo. Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-10 — Diagnóstico (sesión 134)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último fetch de Actions 2026-11-09 (0 artículos). Días sin nuevos: 10 (umbral superado, persiste). GDELT: 100 ventanas (rango agotado). Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-10 — Diagnóstico (sesión 135)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0; último fetch de Actions 2026-11-09 (0 artículos). Días sin nuevos: 10 (umbral superado, persiste). GDELT: 100 ventanas (rango agotado). Acción requerida: expandir rango/fuentes de fetch.

## 2026-11-11 — Diagnóstico (sesión 136)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (cron de hoy aún no corre a las 00:10 UTC). Run #168 de Actions (2026-11-10 18:22 UTC) exitoso pero sin commit: 0 artículos, ventanas GDELT 100→100. Sin artículos desde 2026-10-31 → días sin nuevos: 11 (umbral superado, persiste). Las últimas ventanas GDELT (`20260917_2026110x`) apuntan al presente, no al backfill 2015-2018. Acción requerida: corregir cursor de `fetch_gdelt_historical()` / ampliar fuentes (cambio en `scripts/`, requiere merge humano). El entorno requirió `python -m pip install -r requirements.txt`.

## 2026-11-11 — Diagnóstico (sesión 137)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (08:10 UTC; el cron diario de las 11:00 UTC aún no corre). Sin corridas de Actions desde el run #168 (2026-11-10 18:22 UTC, éxito, sin commit). Sin artículos desde 2026-10-31 → días sin nuevos: 11 (umbral superado, persiste). GDELT: 100 ventanas, sin cambio, ancladas al presente y no al backfill 2015-2018. Acción requerida: corregir cursor de `fetch_gdelt_historical()` / ampliar fuentes (cambio en `scripts/`, requiere merge humano). Nota de entorno: `python` apunta a 3.11 sin dependencias; usar `python3.13`.

## 2026-11-12 — Diagnóstico (sesión 138)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (08:10 UTC; el cron diario aún no corre). Run #169 de Actions (2026-11-11 18:13 UTC) exitoso pero sin commit: 0 artículos, ventanas GDELT 100→100. Sin artículos desde 2026-10-31 → días sin nuevos: 12 (umbral superado, persiste). GDELT: 100 ventanas ancladas al presente y no al backfill 2015-2018. Acción requerida: corregir cursor de `fetch_gdelt_historical()` / ampliar fuentes (cambio en `scripts/`, requiere merge humano). Nota de entorno: `python` apunta a 3.11 sin dependencias; usar `python3.13`.

## 2026-11-12 — Diagnóstico (sesión 139)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (16:10 UTC; el cron diario aún no corre — suele dispararse con retraso, ~18-21 UTC). Sin corridas de Actions desde el run #169 (2026-11-11 18:13 UTC, éxito, sin commit). Sin artículos desde 2026-10-31 → días sin nuevos: 12 (umbral superado, persiste). GDELT: 100 ventanas, sin cambio, ancladas al presente y no al backfill 2015-2018. Acción requerida: corregir cursor de `fetch_gdelt_historical()` / ampliar fuentes (cambio en `scripts/`, requiere merge humano). Nota de entorno: `python` apunta a 3.11 sin dependencias; usar `python3.13`.

## 2026-11-13 — Diagnóstico (sesión 140)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (00:10 UTC; el cron diario aún no corre). El fetch de Actions corrió ayer (commit `11bb2f6`, 2026-11-12 18:45 UTC): 0 artículos, ventanas GDELT 100→101 (nueva `20260917_20261111`, anclada al presente). Sin artículos desde 2026-10-31 → días sin nuevos: 13 (umbral superado, persiste). El fetch funciona pero no encuentra contenido: las ventanas nuevas no avanzan sobre el backfill 2015-2018. Acción requerida: corregir cursor de `fetch_gdelt_historical()` / ampliar fuentes (cambio en `scripts/`, requiere merge humano). Nota de entorno: `python` apunta a 3.11 sin dependencias; instalar con `python -m pip install -r requirements.txt`.

## 2026-11-13 — Diagnóstico (sesión 141)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (08:10 UTC; el cron diario aún no corre). Último commit de Actions en `sources/`: `11bb2f6` (2026-11-12 18:45 UTC, 0 artículos). Sin artículos desde 2026-10-31 → días sin nuevos: 13 (umbral superado, persiste). GDELT: 101 ventanas, sin cambio.
- **Diagnóstico afinado** (corrige la nota "cursor anclado al presente" de sesiones previas): revisando `fetch_gdelt_historical()` y `_gdelt_windows`, las 37 ventanas trimestrales 2017-03-30 → 2026-06-17 están completas; las 64 restantes son re-consultas diarias del trimestre en curso (la clave incluye la fecha de fin = ayer), lo cual es normal. Lo que nunca se completa son las 9 ventanas 2015-01-01 → 2017-03-29: fallan en cada corrida y se reintentan indefinidamente. Hipótesis: la DOC API v2 de GDELT no cubre fechas anteriores a 2017-01-01 (no verificada: esta sesión no tiene salida de red hacia api.gdeltproject.org, 403 del proxy). Por tanto GDELT ya está agotado para 2017→hoy y no puede aportar el backfill 2015-2016.
- Acción requerida (humana): correr manualmente el workflow "Crawl Histórico" (`wiki_historical.yml`, cdx/sitemap) para 2015-2016 y/o ampliar fuentes; opcional: `gdelt.date_range.start: "2017-01-01"` en `config/sources.yaml` para recuperar ene-mar 2017. Nota de entorno: `python` apunta a 3.11 sin dependencias; usar `python3.13`.

## 2026-11-13 — Diagnóstico (sesión 142)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (16:10 UTC; el cron diario aún no corre). Última corrida de Actions: run #170 (2026-11-12 18:38 UTC, éxito, commit `11bb2f6`, 0 artículos). Sin artículos desde 2026-10-31 → días sin nuevos: 13 (umbral superado, persiste). GDELT: 101 ventanas, sin cambio. Diagnóstico de sesión 141 sigue vigente; acción requerida (humana): "Crawl Histórico" 2015-2016 y/o ampliar fuentes.

## 2026-11-14 — Diagnóstico (sesión 143)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (el cron diario aún no corre). Última corrida de Actions: run #171 (2026-11-13 18:17 UTC, éxito, sin commit: 0 artículos). Último commit en `sources/`: `11bb2f6` (2026-11-12). Sin artículos desde 2026-10-31 → días sin nuevos: 14 (umbral superado, persiste). GDELT: 101 ventanas, sin cambio. Diagnóstico de sesión 141 vigente; acción requerida (humana): correr "Crawl Histórico" para 2015-2016 y/o ampliar fuentes.

## 2026-11-14 — Diagnóstico (sesión 144)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (08:10 UTC; el cron diario aún no corre). Última corrida de Actions: run #171 (2026-11-13 18:17 UTC, éxito, sin commit: 0 artículos). Último commit en `sources/`: `11bb2f6` (2026-11-12). Sin artículos desde 2026-10-31 → días sin nuevos: 14 (umbral superado, persiste). GDELT: 101 ventanas, sin cambio. Diagnóstico de sesión 141 vigente; acción requerida (humana): correr "Crawl Histórico" para 2015-2016 y/o ampliar fuentes.

## 2026-11-14 — Diagnóstico (sesión 145)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (16:10 UTC; el cron diario de hoy aún no corre, suele correr ~18:15 UTC). Última corrida de Actions: run #171 (2026-11-13 18:17 UTC, éxito, sin commit: 0 artículos). Último commit en `sources/`: `11bb2f6` (2026-11-12). Sin artículos desde 2026-10-31 → días sin nuevos: 14 (umbral superado, persiste). GDELT: 101 ventanas, sin cambio. Diagnóstico de sesión 141 vigente; acción requerida (humana): correr "Crawl Histórico" (`wiki_historical.yml`) para 2015-2016 y/o ampliar fuentes RSS.

## 2026-11-15 — Diagnóstico (sesión 146)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (00:10 UTC; el cron diario de hoy aún no corre). Última corrida de Actions: run #172 (2026-11-14 16:47 UTC, éxito, sin commit: 0 artículos). Último commit en `sources/`: `11bb2f6` (2026-11-12). Sin artículos desde 2026-10-31 → días sin nuevos: 15 (umbral superado, persiste). GDELT: 101 ventanas, sin cambio. Acción requerida (humana): correr "Crawl Histórico" (`wiki_historical.yml`) para 2015-2016 y/o ampliar fuentes RSS.

## 2026-11-15 — Diagnóstico (sesión 147)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (08:10 UTC; el cron diario de hoy aún no corre). Última corrida de Actions: run #172 (2026-11-14 16:47 UTC, éxito, sin commit: 0 artículos). Último commit en `sources/`: `11bb2f6` (2026-11-12). Sin artículos desde 2026-10-31 → días sin nuevos: 15 (umbral superado, persiste). GDELT: 101 ventanas, sin cambio. Acción requerida (humana): correr "Crawl Histórico" (`wiki_historical.yml`) para 2015-2016 y/o ampliar fuentes RSS.

## 2026-11-15 — Diagnóstico (sesión 148)
- Pendientes: 0 (69/69). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (16:10 UTC; el cron diario de hoy aún no corre). Última corrida de Actions: run #172 (2026-11-14 16:47 UTC, éxito, sin commit: 0 artículos). Último commit en `sources/`: `11bb2f6` (2026-11-12). Sin artículos desde 2026-10-31 → días sin nuevos: 15 (umbral de 3 superado). Ventanas GDELT: 101. El fetch funciona técnicamente; el rango GDELT/RSS no produce contenido nuevo. Acción humana recomendada: ejecutar `wiki_historical.yml` (2015-2016) y/o ampliar fuentes RSS.

## 2026-11-16 00:09
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-11-16 — Ingesta (sesión 149)
- Pendientes al iniciar: 1 (69/70). Ingestado 1 artículo genuino sobre agro panameño: [MIDA impulsa el sector agropecuario en Panamá Oeste con asistencia técnica y capacitaciones](summaries/20250605_midagobpa_mida-asistencia-tecnica-panama-oeste.md) (MIDA, 2025-06-05; solo extracto, `full_text` nulo). Actualizado `entities/mida.md` (nueva sección "Extensión Agrícola Regional — Panamá Oeste"), `index.md`. Sin topics modificados (el extracto no aporta datos de rubros). Falsos positivos: 0.
- Diagnóstico: Actions descargó 1 artículo nuevo (`6e62a62`, 2026-11-15 17:37 UTC) → racha de 15 días sin nuevos cerrada; días sin nuevos: 1. Artículos nuevos hoy: 0 (00:10 UTC, cron diario aún no corre). Ventanas GDELT: 101. Pendientes al final: 0 (70/70).

## 2026-11-16 — Diagnóstico (sesión 150, 08:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron diario de hoy aún no corre (suele dispararse ~16-19 UTC). Última corrida de Actions: run #173 (2026-11-15 17:29-17:37 UTC, éxito, commit `6e62a62` con 1 artículo, ingestado en sesión 149). Ventanas GDELT: 101. Días sin nuevos: 1 (bajo el umbral de 3). Sin acción requerida.

## 2026-11-16 — Diagnóstico (sesión 151, 16:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron diario de hoy aún no corre. Última corrida de "Fetch Diario": run #173 (2026-11-15 17:29-17:37 UTC, éxito, commit `6e62a62`, 1 artículo ya ingestado). Ventanas GDELT: 101. Días sin nuevos: 1 (bajo el umbral de 3). Sin acción requerida.

## 2026-11-17 — Diagnóstico (sesión 152, 00:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (00:10 UTC; el cron diario de hoy aún no corre). El fetch de Actions del 2026-11-16 corrió con éxito: commit `cab4c45` (20:52 UTC, 0 artículos nuevos, solo `processed.json`). Ventanas GDELT: 102 (+1). Último artículo nuevo: 2026-11-15 → días sin nuevos: 2 (bajo el umbral de 3). Sin acción requerida.

## 2026-11-17 — Diagnóstico (sesión 153, 08:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron diario de hoy aún no corre. Última corrida de "Fetch Diario": run #174 (2026-11-16 20:44-20:52 UTC, éxito, commit `cab4c45`, 0 artículos nuevos). Ventanas GDELT: 102. Días sin nuevos: 2 (bajo el umbral de 3). Sin acción requerida; vigilar si el cron de hoy trae 0 (alcanzaría el umbral).

## 2026-11-17 — Diagnóstico (sesión 154, 16:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron diario de hoy aún no corre (verificado vía `actions_list`: última corrida "Fetch Diario" sigue siendo run #174, 2026-11-16 20:44-20:52 UTC, éxito, commit `cab4c45`, 0 artículos). Ventanas GDELT: 102 (sin cambio). Último artículo nuevo: 2026-11-15 → días sin nuevos: 2 (bajo el umbral de 3). Nota: el entorno de la sesión no traía `click` instalado; se resolvió con `python -m pip install -r requirements.txt`. Vigilar el cron de hoy: si trae 0, mañana se alcanza el umbral de 3 días.

## 2026-11-18 — Diagnóstico (sesión 155, 00:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (00:10 UTC; el cron de hoy aún no corre).
- **Umbral alcanzado: 3 días sin artículos nuevos** (último: 2026-11-15). El cron del 2026-11-17 corrió (run #175, id 44159080267, 19:29-19:37 UTC, `success`) pero terminó sin commit ("ℹ Sin artículos nuevos", ni siquiera `processed.json`). Log del job (`get_job_logs`): RSS IICA y La Prensa → `GET blocked (403/429)`; DDG → 0 resultados nuevos; GDELT → "error de red" o `403/429` en las 10 ventanas intentadas (2015-01-01→2017-03-29 y 2026-09-17→2026-11-16). Ventanas GDELT: 102 (sin avance).
- Diagnóstico: el workflow funciona; las fuentes externas bloquean/limitan las IPs de los runners de GitHub Actions. Acción humana recomendada: (1) más espaciado/backoff entre peticiones GDELT o menos ventanas por corrida; (2) fuentes RSS alternativas (MIDA, TVN, La Estrella); (3) re-ejecutar manualmente el fetch más tarde.

## 2026-11-18 — Diagnóstico (sesión 156, 08:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron diario de hoy aún no corre (verificado vía `actions_list`: `total_count=175`, último run #175 del 2026-11-17 19:29-19:37 UTC, `success`, sin commit). Ventanas GDELT: 102 (sin avance). Último artículo nuevo: 2026-11-15 → días sin nuevos: 3 (umbral alcanzado, persiste). Causa diagnosticada en sesión 155 (bloqueo 403/429 de RSS/GDELT en runners) sigue vigente; requiere acción humana.

## 2026-11-18 — Diagnóstico (sesión 157, 16:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron diario de hoy aún no corre (verificado vía `actions_list`: `total_count=175`, último run #175 del 2026-11-17 19:29-19:37 UTC, `success`, sin commit; las corridas recientes disparan ~19:30-20:45 UTC). Último commit en `sources/`: `cab4c45` (2026-11-16, 0 artículos). Ventanas GDELT: 102 (sin avance). Último artículo nuevo: 2026-11-15 → días sin nuevos: 3 (umbral alcanzado, persiste). Causa diagnosticada en sesión 155 (bloqueo 403/429 de RSS y GDELT desde los runners) sigue vigente; acción humana recomendada sin cambios.

## 2026-11-19 — Diagnóstico (sesión 158, 08:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (08:10 UTC; el cron de hoy aún no corre). El cron del 2026-11-18 corrió (run #176, id 44377817120, 19:11-19:18 UTC, `success`, verificado vía `actions_list`) y commiteó `bffb300` con 0 artículos nuevos (solo `processed.json`); ventanas GDELT 102→103. Último artículo nuevo: 2026-11-15 → días sin nuevos: 4 (umbral de 3 superado). El workflow opera; la causa sigue siendo la falta de resultados de las fuentes (bloqueo 403/429 de RSS/GDELT diagnosticado en sesión 155). Acción humana recomendada sin cambios. Nota: `click` no venía instalado en el contenedor; se instaló con `python -m pip`.

## 2026-11-19 — Diagnóstico (sesión 159, 16:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron diario de hoy aún no corre (verificado vía `actions_list`: `total_count=176`, último run #176 del 2026-11-18 19:11-19:18 UTC, `success`, commit `bffb300`, 0 artículos). Ventanas GDELT: 103 (sin cambio). Último artículo nuevo: 2026-11-15 → días sin nuevos: 4 (umbral de 3 superado, persiste). Causa diagnosticada en sesión 155 (bloqueo 403/429 de RSS/GDELT en runners) sigue vigente; acción humana recomendada sin cambios. Nota: `click` no venía instalado; se instaló con `python -m pip install -r requirements.txt`.


## 2026-11-20 — Diagnóstico (sesión 160, 00:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron de hoy aún no corre. El run #177 (2026-11-19 19:15-19:24 UTC, `success`) no produjo commit en `sources/`. Ventanas GDELT: 103 (sin cambio). Último artículo nuevo: 2026-11-15 → días sin nuevos: 5 (umbral de 3 superado, persiste). Causa de la sesión 155 (bloqueo 403/429 de RSS/GDELT en runners) sigue vigente; acción humana recomendada sin cambios. Nota: `click` no venía instalado; se instaló con `python3 -m pip install -r requirements.txt`.


## 2026-11-20 — Diagnóstico (sesión 161, 08:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron de hoy aún no corre (último run #177, 2026-11-19, `success`, sin commit en `sources/`). Ventanas GDELT: 103. Días sin nuevos: 5 (umbral superado, persiste). Causa de la sesión 155 (bloqueo 403/429 en runners) vigente; acción humana recomendada sin cambios.


## 2026-11-20 — Diagnóstico (sesión 162, 16:10 UTC)
- Pendientes: 0 (70/70). Sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el cron de hoy aún no corre (último run programado #177, 2026-11-19, `success`, sin commit en `sources/`). Ventanas GDELT: 103. Días sin nuevos: 5 (umbral superado, persiste). Causa de la sesión 155 (bloqueo 403/429) vigente; acción humana recomendada sin cambios.


## 2026-11-21 — Ingesta (sesión 163)
- Ingestado 1 artículo (pendiente): MIDA 2022-11-29, reporte semanal de siembra de arroz (82,895.7 ha; solo extracto). Resumen: `summaries/20221129_midagobpa_rinden-informe-siembra-arroz.md`; actualizado `topics/arroz.md`; `index.md` y `metrics.md` actualizados. Falsos positivos: 0. Pendientes: 0 (71/71). Nota: `click` no venía instalado; se instaló con `python -m pip install -r requirements.txt`. Diagnóstico de fuentes (sesión 155) sin cambios; acción humana recomendada vigente.

## 2026-11-21 00:09
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-11-21 — Diagnóstico (sesión 164)
- Pendientes: 0 (71/71). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy en `sources/articles/`; ventanas GDELT: 104. `click`/`rich` no estaban instalados; se instalaron con `python -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 sin cambios (bloqueo 403/429 de RSS/GDELT); acción humana recomendada vigente.

## 2026-11-22 — Diagnóstico (sesión 165)
- Pendientes: 0 (71/71). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 104. Dependencias reinstaladas con `python -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 sin cambios (bloqueo 403/429 de RSS/GDELT); acción humana recomendada vigente.

## 2026-11-22 — Diagnóstico (sesión 166)
- Pendientes: 0 (71/71). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 104. Dependencias reinstaladas con `python3 -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 sin cambios (bloqueo 403/429 de RSS/GDELT); acción humana recomendada vigente.

## 2026-11-23 — Diagnóstico (sesión 167)
- Pendientes: 0 (71/71). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105 (+1). Fetch de Actions corrió 2026-11-22 (commit 9f9515c) con 0 artículos nuevos. Dependencias instaladas con `python3 -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 sin cambios (bloqueo 403/429 de RSS/GDELT); acción humana recomendada vigente.

## 2026-11-23 — Diagnóstico (sesión 168)
- Pendientes: 0 (71/71). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105 (sin cambio). Último commit en `sources/` 2026-11-22 (9f9515c, 0 artículos). Diagnóstico de la sesión 155 sin cambios (bloqueo 403/429 de RSS/GDELT); acción humana recomendada vigente.

## 2026-11-23 — Diagnóstico (sesión 169)
- Pendientes: 0 (71/71). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105 (sin cambio). Actions: run #180 (2026-11-22) success con 0 artículos; run de hoy aún no arrancó a las 16:09 UTC (cron 11:00 UTC; runs recientes arrancan con ~7 h de retraso). Dependencias instaladas con `python -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 sin cambios (bloqueo 403/429 de RSS/GDELT); acción humana recomendada vigente.

## 2026-11-24 00:09
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-11-24 — Ingesta (sesión 170)
- Ingestado 1 artículo genuino (pendiente previo): MIDA 2026-09-30, viceministro visita proyecto de café robusta de Anconia Hub (Finca Las Canarias, Colón; solo extracto). Resumen: `summaries/20260930_midagobpa_viceministro-finca-cafe-robusta-colon.md`; actualizados `topics/cafe_cacao.md` y `entities/mida.md`. Falsos positivos: 0. Pendientes: 0 (72/72). Artículos nuevos hoy en `sources/articles/`: 0 (el ingestado ya estaba descargado); ventanas GDELT: 105 (sin cambio). Dependencias reinstaladas con `python3 -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 vigente (bloqueo 403/429 de RSS/GDELT); acción humana recomendada sin cambios.

## 2026-11-24 — Diagnóstico (sesión 171)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105. Actions: run #181 (2026-11-23 22:18 UTC) success; run de hoy aún no corre. Dependencias Python reinstaladas.

## 2026-11-24 — Diagnóstico (sesión 172)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105. Actions: Fetch Diario #181 (2026-11-23 22:18 UTC) success; run de hoy aún no corre. Nota: `python` es 3.11 y las dependencias están en 3.13; usar `python3.13 wiki_agro.py`.

## 2026-11-25 — Diagnóstico (sesión 173)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105 (sin cambio). Actions: Fetch Diario #182 (2026-11-24 20:56 UTC) success pero sin commit en `sources/` (0 artículos, sin avance de ventanas); run de hoy aún no corre. Tercer día sin artículos nuevos en `sources/articles/` se alcanzaría si el run de hoy tampoco trae (último: 2026-11-23). Diagnóstico de la sesión 155 vigente.

## 2026-11-25 — Diagnóstico (sesión 174)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105 (sin cambio). Actions: Fetch Diario #182 (2026-11-24 20:56 UTC) success sin commit en `sources/`; run de hoy aún no corre (08:09 UTC). Días sin artículos nuevos: 2 (último 2026-11-23). Diagnóstico de la sesión 155 vigente.

## 2026-11-25 — Diagnóstico (sesión 175)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 105 (sin cambio). Último commit en `sources/` 2026-11-23 (4110534, 1 artículo). `git pull`/`fetch` de origin devolvió HTTP 503 en todos los reintentos y el MCP de GitHub no conectó, por lo que no se verificó el run de Actions de hoy (16:13 UTC, antes del arranque habitual ~18:00 UTC). Dependencias instaladas con `python -m pip install -r requirements.txt`. Fetch Diario #182 (2026-11-24) fue el último run verificado por sesiones previas. Diagnóstico de la sesión 155 vigente (bloqueo 403/429 de RSS/GDELT); acción humana recomendada sin cambios.

## 2026-11-26 — Diagnóstico (sesión 176, 00:09 UTC)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de Actions de hoy aún no corre; cron 11:00 UTC, arranque habitual ~18:00-20:00 UTC). El run de ayer sí corrió: commit 8c8a5d5 (2026-11-25 20:25 UTC) "0 artículos nuevos descargados"; ventanas GDELT 105→106. Días completos sin artículos nuevos: 2 (2026-11-24 y 2026-11-25; último con contenido 2026-11-23). Si el run de hoy tampoco trae artículos se alcanza el umbral de 3 días. Diagnóstico de la sesión 155 vigente (bloqueo 403/429 de RSS/GDELT); acción humana recomendada sin cambios.

## 2026-11-26 — Diagnóstico (sesión 177, 08:09 UTC)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 106 (sin cambio). Actions: Fetch Diario #183 (2026-11-25 20:18 UTC) success con 0 artículos (commit 8c8a5d5); run de hoy aún no corre (cron 11:00 UTC, arranque habitual ~18:00-20:00 UTC). Días completos sin artículos nuevos: 2 (último con contenido 2026-11-23). Diagnóstico de la sesión 155 vigente. Nota: dependencias instaladas con `python -m pip install`.

## 2026-11-26 — Diagnóstico (sesión 178, 16:10 UTC)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 106 (sin cambio). Actions (verificado vía `actions_list`, schedule total_count=183): último Fetch Diario #183 (id 45693635495, 2026-11-25 20:18-20:25 UTC, success, commit 8c8a5d5 con 0 artículos); run de hoy aún no corre (cron 11:00 UTC, arranque habitual ~18:00-22:00 UTC). Días completos sin artículos nuevos: 2 (último con contenido 2026-11-23); umbral de 3 se alcanza si el run de hoy tampoco trae. Diagnóstico de la sesión 155 vigente (bloqueo 403/429 de RSS/GDELT).

## 2026-11-27 — Diagnóstico (sesión 179, 00:09 UTC)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre). Actions: Fetch Diario #184 (id 45887202240, 2026-11-26 19:55-20:02 UTC) success, commit 9c40397 con 0 artículos; ventanas GDELT 106→107. Días completos sin artículos nuevos: 3 (último con contenido 2026-11-23) — **umbral de fallo de 3 días alcanzado**. Diagnóstico de la sesión 155 vigente (bloqueo 403/429 de RSS/GDELT); acción humana recomendada: revisar/ampliar fuentes.

## 2026-11-27 — Diagnóstico (sesión 180, 08:09 UTC)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 107 (sin cambio). Actions (verificado vía `actions_list`, schedule total_count=184): último Fetch Diario #184 (id 45887202240, 2026-11-26 19:55-20:02 UTC, success, commit 9c40397 con 0 artículos); run de hoy aún no corre (cron 11:00 UTC, arranque habitual ~18:00-22:00 UTC). Días completos sin artículos nuevos: 3 (último con contenido 2026-11-23) — **umbral de fallo alcanzado**. Diagnóstico de la sesión 155 vigente (bloqueo 403/429 de RSS/GDELT); acción humana recomendada: revisar/ampliar fuentes.

## 2026-11-27 — Diagnóstico (sesión 181, 16:09 UTC)
- Pendientes: 0 (72/72). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy; ventanas GDELT: 107 (sin cambio). Actions (verificado vía `actions_list`, schedule total_count=184): último Fetch Diario #184 (id 45887202240, 2026-11-26 19:55-20:02 UTC, success, commit 9c40397 con 0 artículos); run de hoy aún no corre (cron 11:00 UTC, arranque habitual ~18:00-22:00 UTC). Días completos sin artículos nuevos: 3 (último con contenido 2026-11-23) — **umbral de fallo alcanzado**. Diagnóstico de la sesión 155 vigente (bloqueo 403/429 de RSS/GDELT); acción humana recomendada: revisar/ampliar fuentes.

## 2026-11-28 08:10
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-11-28 — Ingesta (sesión 182, 08:10 UTC)
- Ingestado 1 artículo genuino (0 falsos positivos): MIDA, 2026-11-25, "Fortalecimiento de la extensión agropecuaria y acciones ante la temporada seca marcan jornada del MIDA en Coclé" (solo extracto, `full_text` nulo). Resumen: `summaries/20261125_midagobpa_extension-agropecuaria-temporada-seca-cocle.md`. Actualizados: `topics/cambio_climatico.md`, `entities/mida.md`, `index.md`. Pendientes: 0 (73/73). Fetch Diario del 2026-11-27 corrió (commit 30fc79d, 19:51 UTC, 1 artículo nuevo) — se rompe la racha de días sin artículos (último con contenido: 2026-11-27). Artículos nuevos hoy: 0 (el run de hoy aún no corre; cron 11:00 UTC, arranque habitual ~18:00-22:00 UTC). Ventanas GDELT: 108 (+1). Dependencias instaladas con `python -m pip install click rich` (faltaban en el entorno). Diagnóstico de la sesión 155 (bloqueo 403/429 de RSS/GDELT) parcialmente vigente: el volumen sigue muy bajo (~1 artículo/run).

## 2026-11-29 — Diagnóstico (sesión 183, 00:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre; cron 11:00 UTC). Actions (verificado vía `actions_list`, schedule total_count=186): Fetch Diario #186 (id 46176722014, 2026-11-28 18:35-18:43 UTC, success) terminó sin commit en `sources/` → 0 artículos nuevos el 2026-11-28. Ventanas GDELT: 108 (sin cambio). Días completos sin artículos nuevos: 1 (último con contenido: 2026-11-27). Diagnóstico de la sesión 155 (bloqueo 403/429 de RSS/GDELT) vigente; volumen muy bajo, se recomienda ampliar fuentes.

## 2026-11-29 — Diagnóstico (sesión 184, 08:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre; cron 11:00 UTC). Actions (verificado vía `actions_list`, schedule total_count=186, sin cambio): último run #186 (2026-11-28, success) sin commit en `sources/`. Ventanas GDELT: 108 (sin cambio). Días completos sin artículos nuevos: 1 (último con contenido: 2026-11-27). Dependencias reinstaladas con `python -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 (bloqueo 403/429 de RSS/GDELT) vigente.

## 2026-11-29 — Diagnóstico (sesión 185, 16:10 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre a las 16:10 UTC; cron 11:00 UTC). Actions (verificado vía `actions_list`, schedule total_count=186, sin cambio): último run #186 (2026-11-28, success) sin commit en `sources/`. Ventanas GDELT: 108 (sin cambio). Días completos sin artículos nuevos: 1 (último con contenido: 2026-11-27). Dependencias reinstaladas con `python -m pip install -r requirements.txt`. Diagnóstico de la sesión 155 vigente.

## 2026-11-30 — Diagnóstico (sesión 186, 00:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre; cron 11:00 UTC). Actions (verificado vía `actions_list`, schedule total_count=187): Fetch Diario #187 (2026-11-29, success) sin commit en `sources/` → 0 artículos el 2026-11-29. Ventanas GDELT: 108 (sin cambio). Días completos sin artículos nuevos: 2 (último con contenido: 2026-11-27). Dependencias reinstaladas con `python -m pip install`. Diagnóstico de la sesión 155 vigente.

## 2026-11-30 — Diagnóstico (sesión 187, 08:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre; cron 11:00 UTC). Actions (verificado vía `gh api`): último run schedule #187 (2026-11-29, success) sin commit en `sources/`. Ventanas GDELT: 108 (sin cambio). Días completos sin artículos nuevos: 2 (último con contenido: 2026-11-27). Sin cambios vs. sesión 186; diagnóstico de la sesión 155 vigente.

## 2026-11-30 — Diagnóstico (sesión 188, 16:10 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre a las 16:10 UTC; cron 11:00 UTC). Actions (verificado vía `gh api`): último run schedule #187 (2026-11-29, success) sin commit en `sources/`. Ventanas GDELT: 108 (sin cambio). Días completos sin artículos nuevos: 2 (último con contenido: 2026-11-27). Dependencias reinstaladas con `python -m pip install`. Diagnóstico de la sesión 155 vigente.

## 2026-12-01 — Diagnóstico (sesión 189, 00:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre; cron 11:00 UTC). Actions (verificado vía `gh api`): Fetch Diario #188 (2026-11-30 23:49 UTC, success, fetch ~7 min) sin commit en `sources/` → 0 artículos el 2026-11-30. Ventanas GDELT: 108 (sin cambio). **Días completos sin artículos nuevos: 3 (2026-11-28, -29, -30) — umbral de fallo del sistema alcanzado.** El job no falla técnicamente; las fuentes no devuelven contenido nuevo (diagnóstico de la sesión 155: bloqueo 403/429 RSS/GDELT). Se requiere intervención humana en el fetcher. Dependencias reinstaladas con `python -m pip install`.

## 2026-12-01 — Diagnóstico (sesión 190, 08:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre; cron 11:00 UTC). Actions (verificado vía `gh api`): último run schedule #188 (2026-11-30, success) sin commit en `sources/`. Ventanas GDELT: 108 (sin cambio). **Días completos sin artículos nuevos: 3 (último con contenido: 2026-11-27) — umbral de fallo sigue alcanzado.** Diagnóstico de la sesión 155 vigente; se requiere intervención humana en el fetcher. Dependencias reinstaladas con `python -m pip install`.

## 2026-12-01 — Diagnóstico (sesión 191, 16:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre a las 16:09 UTC; cron 11:00 UTC). Actions (verificado vía `gh api`): último run schedule #188 (2026-11-30, success) sin commit en `sources/`. Ventanas GDELT: 108 (sin cambio). **Días completos sin artículos nuevos: 3 (último con contenido: 2026-11-27) — umbral de fallo sigue alcanzado.** Diagnóstico de la sesión 155 vigente; se requiere intervención humana en el fetcher. Dependencias reinstaladas con `python -m pip install`.

## 2026-12-02 — Diagnóstico (sesión 192, 00:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Actions (verificado vía `gh api`): último run schedule #188 (2026-11-30, success) sin commit en `sources/`; no hubo run schedule el 2026-12-01. Ventanas GDELT: 108 (sin cambio). **Días completos sin artículos nuevos: 4 (último con contenido: 2026-11-27) — umbral de fallo alcanzado.** Diagnóstico de la sesión 155 vigente; se requiere intervención humana en el fetcher. Dependencias reinstaladas con `python -m pip install`.

## 2026-12-02 — Diagnóstico (sesión 193, 08:09 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (el run de hoy aún no corre; cron 11:00 UTC). Actions (verificado vía `gh api`): último run del Fetch Diario #188 (2026-11-30, success) sin commit en `sources/`; no hubo run el 2026-12-01. Ventanas GDELT: 108 (sin cambio). **Días completos sin artículos nuevos: 4 (último con contenido: 2026-11-27) — umbral de fallo alcanzado.** Diagnóstico de la sesión 155 vigente; se requiere intervención humana en el fetcher. Dependencias instaladas con `python -m pip install`.

## 2026-12-02 — Diagnóstico (sesión 194, 16:10 UTC)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Actions (verificado vía `gh api`): Fetch Diario #189 corrió hoy (2026-12-02 08:21 UTC, success) sin commit en `sources/` (0 artículos). Ventanas GDELT: 108 (sin cambio). **Días completos sin artículos nuevos: 4 (último con contenido: 2026-11-27) — umbral de fallo alcanzado.** El cron funciona; el fetch no trae contenido (diagnóstico de la sesión 155 vigente). Se requiere intervención humana en el fetcher. Dependencias instaladas con `python -m pip install`.

## 2026-12-03 — Diagnóstico (sesión 195)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Actions (verificado vía `gh api`): último Fetch Diario #189 (2026-12-02 08:21 UTC, success) sin commit en `sources/`; sin run hoy aún. Último commit con artículos en `sources/`: 30fc79d (2026-11-27). Ventanas GDELT: 108. 5 días completos sin artículos: umbral de fallo superado; requiere intervención humana en el fetcher (diagnóstico sesión 155 vigente).

## 2026-12-03 — Diagnóstico (sesión 196)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Último run Fetch Diario #189 (2026-12-02, success, sin commit en `sources/`); sin run hoy. Ventanas GDELT: 108. Días sin artículos nuevos: 5 (umbral superado). Requiere intervención humana en el fetcher.

## 2026-12-03 — Diagnóstico (sesión 197)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Fetch Diario #190 corrió hoy (13:00 UTC, success, commit `92ca57d` con 0 artículos; ventanas GDELT 108→109). Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 5 (umbral superado). El cron funciona pero las fuentes no devuelven contenido nuevo; requiere intervención humana en el fetcher.

## 2026-12-04 — Diagnóstico (sesión 198)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Último Fetch Diario #190 (2026-12-03 13:00 UTC, success, 0 artículos); sin run hoy aún (00:09 UTC). Ventanas GDELT: 109. Último artículo nuevo: 2026-11-27. Días completos sin artículos nuevos: 6 (umbral superado). Requiere intervención humana en el fetcher. Dependencias instaladas con `python -m pip install`.

## 2026-12-04 — Diagnóstico (sesión 199)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Último Fetch Diario #190 (2026-12-03 13:00 UTC, success, 0 artículos); sin run hoy aún (08:09 UTC). Ventanas GDELT: 109. Último artículo nuevo: 2026-11-27. Días completos sin artículos nuevos: 6 (umbral superado). Requiere intervención humana en el fetcher.

## 2026-12-04 — Diagnóstico (sesión 200)
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Último Fetch Diario #190 (2026-12-03 13:00 UTC, success, 0 artículos); sin run hoy aún (16:09 UTC). Ventanas GDELT: 109. Último artículo nuevo: 2026-11-27. Días completos sin artículos nuevos: 6 (umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-05] routine | Sesión 201 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (00:08 UTC, cron de hoy aún no corre). Fetch Diario #191 (2026-12-04 19:30 UTC, success, commit `1a4e2a2`, 0 artículos). Ventanas GDELT: 110 (+1). Último artículo nuevo: 2026-11-27. Días completos sin artículos nuevos: 7 (umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-05] routine | Sesión 202 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (08:08 UTC). Último Fetch Diario #191 (2026-12-04 19:30 UTC, success, 0 artículos); sin run hoy aún. Ventanas GDELT: 110. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 8 (umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-05] routine | Sesión 203 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Último commit de fetch en sources/: 2026-12-04 (0 artículos). Ventanas GDELT: 110. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 8 (umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-06] routine | Sesión 204 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (00:08 UTC). Fetch Diario #192 corrió 2026-12-05 19:00 UTC (success, 0 artículos). Ventanas GDELT: 111. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 9 (umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-06] routine | Sesión 205 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Fetch Diario #192 (2026-12-05 19:00 UTC, success, 0 artículos); sin run nuevo hoy. Ventanas GDELT: 111. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 9 (umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-06] routine | Sesión 206 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (16:09 UTC). Último Fetch Diario #192 (2026-12-05 19:00 UTC, success, 0 artículos); el run de hoy aún no corre (horario habitual ~19:00 UTC). Ventanas GDELT: 111. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 9 (umbral superado). Requiere intervención humana en el fetcher (ampliar consultas/fuentes).

## [2026-12-07] routine | Sesión 207 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (00:08 UTC). Fetch Diario #193 corrió 2026-12-06 18:58 UTC (success, 0 artículos). Ventanas GDELT: 112. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 10 (umbral superado). Requiere intervención humana en el fetcher (ampliar consultas/fuentes).

## [2026-12-07] routine | Sesión 208 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (08:09 UTC). Último Fetch Diario #193 (2026-12-06 18:58 UTC, success, 0 artículos); el run de hoy aún no corre. Ventanas GDELT: 112. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 10 (umbral superado). Requiere intervención humana en el fetcher (ampliar consultas/fuentes).

## [2026-12-07] routine | Sesión 209 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy (16:09 UTC). Último Fetch Diario #193 (2026-12-06 18:58 UTC, success, 0 artículos). Ventanas GDELT: 112. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 10 (umbral superado). Requiere intervención humana en el fetcher (ampliar consultas/fuentes).

## [2026-12-08] routine | Sesión 210 — solo diagnóstico
- Pendientes: 0 (73/73). Sin ingesta ni falsos positivos. 0 artículos nuevos hoy. Último Fetch Diario #193 (2026-12-06 18:58 UTC); no corrió el Fetch Diario del 2026-12-07 (posible cron omitido/deshabilitado). Ventanas GDELT: 112. Último artículo nuevo: 2026-11-27. Días sin artículos nuevos: 11 (umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-08] routine | Sesión 211 — solo diagnóstico
- Pendientes: 0 (73/73). Sin falsos positivos. 0 artículos nuevos hoy. Corrección: Fetch Diario #194 corrió 2026-12-08 00:13 UTC (success, 0 artículos); el cron sigue activo. Ventanas GDELT: 112. Último artículo nuevo: 2026-11-27 (11 días sin nuevos, umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-08] routine | Sesión 212 — solo diagnóstico
- Pendientes: 0 (73/73). Sin falsos positivos. 0 artículos nuevos hoy. Último Fetch Diario #194 (2026-12-08 00:13 UTC, success, 0 artículos). Ventanas GDELT: 112. Último artículo nuevo: 2026-11-27 (11 días sin nuevos, umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-09] routine | Sesión 213 — solo diagnóstico
- Pendientes: 0 (73/73). Sin falsos positivos. 0 artículos nuevos hoy. Último Fetch Diario #195 (2026-12-08 22:09 UTC, success, 0 artículos). Ventanas GDELT: 112. Último artículo nuevo: 2026-11-27 (12 días sin nuevos, umbral superado). Requiere intervención humana en el fetcher.

## [2026-12-09] routine | sesión 214 — diagnóstico
- Pendientes 0 (73/73); sin ingesta ni falsos positivos. 0 artículos nuevos hoy (último: 2026-11-27, 12 días). Fetch Diario #195 success con 0 artículos; GDELT 112 ventanas (sin cambio). Requiere intervención humana en el fetcher.

## [2026-12-09] routine | sesión 215 — diagnóstico
- Pendientes 0 (73/73); sin ingesta ni falsos positivos. 0 artículos nuevos hoy (último: 2026-11-27, 12 días). Fetch Diario #195 success con 0 artículos (aún no corre el de hoy); Promover Wiki #134 success. GDELT 112 ventanas (sin cambio). Requiere intervención humana en el fetcher.

## [2026-12-10] routine | sesión 216 — diagnóstico
- Pendientes 0 (73/73); sin ingesta ni falsos positivos. 0 artículos nuevos hoy (último: 2026-11-27, 13 días). Último Fetch Diario #195 (2026-12-08 22:09 UTC) success con 0 artículos; el cron del 2026-12-09 aún no ha corrido. Promover Wiki #135 success. GDELT 112 ventanas (sin cambio). Requiere intervención humana en el fetcher.

## 2026-12-10 08:09
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## [2026-12-10] routine | sesión 217 — ingesta 1 artículo
- Ingestado: [Panamá empieza exportación de piñas de La Chorrera al mercado chino](summaries/20191001_prensacom_exportacion-pina-chorrera-china.md) (La Prensa, 2019-10-01; solo extracto). Verificado 100% agro panameño — 0 falsos positivos.
- Página nueva: `topics/frutas.md` (estaba en la taxonomía pero no existía). Actualizadas: `topics/comercio_exterior.md`, `entities/mida.md`, `index.md`.
- Diagnóstico: Fetch Diario #196 (2026-12-10 01:11 UTC, success) trajo **1 artículo nuevo** (backfill 2019) — se rompe la racha de 13 días sin artículos. Pendientes 0 (74/74). GDELT 112 ventanas (sin cambio).

## [2026-12-10] routine | sesión 218 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 1 (Fetch Diario #196, 01:11 UTC, ingestado en sesión 217); no hay fetch nuevo desde entonces. Promover Wiki #137 success. GDELT 112 ventanas (sin cambio). Volumen del fetcher sigue bajo — persiste la recomendación de ampliar consultas/fuentes.

## [2026-12-11] routine | sesión 219 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (sesión a las 00:08 UTC; el Fetch Diario de hoy aún no corre — último #196, 2026-12-10 01:11 UTC, success, 1 artículo). Promover Wiki #138 success. GDELT 112 ventanas (sin cambio). Días sin artículos nuevos: 1. Persiste la recomendación de ampliar consultas/fuentes del fetcher.

## [2026-12-11] routine | sesión 220 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #197 corrió (2026-12-11 03:59 UTC, success) sin traer artículos (sin commit en `sources/`). Promover Wiki #139 success. GDELT 112 ventanas (sin cambio). Días sin artículos nuevos: 1. Persiste la recomendación de ampliar consultas/fuentes del fetcher.

## [2026-12-11] routine | sesión 221 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #197 (03:59 UTC, success) sin artículos; sin fetch nuevo desde entonces. Promover Wiki #140 success. GDELT 112 ventanas (sin cambio). Días sin artículos nuevos: 1. Persiste la recomendación de ampliar consultas/fuentes del fetcher.

## [2026-12-12] routine | sesión 222 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (sesión a las 00:08 UTC; el Fetch Diario de hoy aún no corre — último #197, 2026-12-11 03:59 UTC, success, sin artículos). Promover Wiki #141 success. GDELT 112 ventanas (sin cambio). Días sin artículos nuevos: 2 (umbral: 3). Persiste la recomendación de ampliar consultas/fuentes del fetcher.

## [2026-12-12] routine | sesión 223 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #198 corrió (2026-12-12 03:51 UTC, success) sin traer artículos (sin commit en `sources/`). Promover Wiki #142 success. GDELT 112 ventanas (sin cambio). Días sin artículos nuevos: 2 (umbral: 3). Persiste la recomendación de ampliar consultas/fuentes del fetcher.

## [2026-12-13] routine | sesión 224 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (sesión a las 00:08 UTC; el Fetch Diario de hoy aún no corre — último #198, 2026-12-12 03:51 UTC, success, sin artículos). Promover Wiki #143 success. GDELT 112 ventanas (sin cambio). Días sin artículos nuevos: 3 — **umbral de fallo alcanzado** (último artículo nuevo: 2026-12-10). El fetch corre pero no produce contenido: se requiere ampliar consultas/fuentes del fetcher (intervención humana).

## [2026-12-13] routine | sesión 225 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #199 corrió (2026-12-13 02:28 UTC, success) sin traer artículos (sin commit en `sources/`; último: 2026-12-10 01:18 UTC). Promover Wiki #144 success. GDELT 112 ventanas (sin cambio). Días sin artículos nuevos: 3 — **umbral de fallo confirmado**. Diagnóstico: Actions corre y completa con éxito; 112 ventanas GDELT (≥45, rango agotado/sin resultados nuevos) y RSS (IICA, La Prensa) sin artículos nuevos. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-13] routine | sesión 226 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #199 (2026-12-13 02:28 UTC, success) sin artículos; último commit en `sources/`: 2026-12-10 01:18 UTC. Promover Wiki #145 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 3 — **umbral de fallo**. Acción requerida (humana): ampliar consultas/fuentes del fetcher.

## [2026-12-14] routine | sesión 227 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (sesión a las 00:08 UTC; el Fetch Diario de hoy aún no corre — último #199, 2026-12-13 02:28 UTC, success, sin artículos; último commit en `sources/`: 2026-12-10 01:18 UTC). Promover Wiki #146 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 4 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-14] routine | sesión 228 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #200 corrió (2026-12-14 02:16 UTC, success) sin traer artículos (sin commit en `sources/`; último: 2026-12-10 01:18 UTC). Promover Wiki #147 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 4 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-14] routine | sesión 229 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #200 (2026-12-14 02:16 UTC, success) sin artículos; último commit en `sources/`: 2026-12-10 01:18 UTC. Promover Wiki #148 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 4 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-15] routine | sesión 230 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana (00:08 UTC); el Fetch Diario del 2026-12-15 aún no corre (último #200, 2026-12-14 02:16 UTC, success, sin artículos). Último commit en `sources/`: 2026-12-10 01:18 UTC. Promover Wiki #149 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 5 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-15] routine | sesión 231 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #201 corrió (2026-12-15 08:07→08:15 UTC, success) sin traer artículos (sin commit en `sources/`; último: 2026-12-10 01:18 UTC). Promover Wiki #150 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 5 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-15] routine | sesión 232 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #201 corrió (2026-12-15 08:07→08:15 UTC, success) sin traer artículos (sin commit en `sources/`; último: 2026-12-10 01:18 UTC). Promover Wiki #151 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 5 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-16] routine | sesión 233 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana (00:08 UTC); el Fetch Diario del 2026-12-16 aún no corre (último #201, 2026-12-15 08:15 UTC, success, sin artículos). Último commit en `sources/`: 2026-12-10 01:18 UTC. Promover Wiki #152 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 6 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-16] routine | sesión 234 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #202 corrió (2026-12-16 04:53→05:00 UTC, success) sin traer artículos (sin commit en `sources/`; último: 2026-12-10 01:18 UTC). Promover Wiki #153 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 6 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-16] routine | sesión 235 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — Fetch Diario #202 corrió (2026-12-16 04:53 UTC, success) sin traer artículos (sin commit en `sources/`; último: 2026-12-10 01:18 UTC). Promover Wiki #154 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 6 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-17] routine | sesión 236 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana (00:08 UTC); Fetch Diario #203 corrió (2026-12-16 20:05 UTC, success) sin traer artículos (sin commit en `sources/`; último: 2026-12-10 01:18 UTC). Promover Wiki #155 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 7 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-17] routine | sesión 237 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el Fetch Diario del 2026-12-17 aún no corre (último #203, 2026-12-16 20:05 UTC, success, sin traer artículos; último commit en `sources/`: 2026-12-10 01:18 UTC). Promover Wiki #156 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 7 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-17] routine | sesión 238 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el Fetch Diario del 2026-12-17 aún no corre (último #203, 2026-12-16 20:05 UTC, success, sin traer artículos; último commit en `sources/`: 2026-12-10 01:18 UTC). Promover Wiki #156 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 7 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-18] routine | sesión 239 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana; el Fetch Diario del 2026-12-18 aún no corre (último #204, 2026-12-17 17:00 UTC, success, sin traer artículos; último commit en `sources/`: 2026-12-10 01:18 UTC). Promover Wiki #157 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 8 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-18] routine | sesión 240 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el Fetch Diario del 2026-12-18 aún no corre (último #204, 2026-12-17 17:00 UTC, success, sin traer artículos; último commit en `sources/`: 2026-12-10 01:18 UTC). Promover Wiki #158 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 8 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-18] routine | sesión 241 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — el Fetch Diario del 2026-12-18 aún no corre (último #204, 2026-12-17 17:00 UTC, success, sin traer artículos; último commit en `sources/`: 2026-12-10 01:18 UTC). Promover Wiki #159 success. GDELT 112 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 8 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-19] routine | sesión 242 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana; Fetch Diario del 2026-12-19 aún no corre. Fetch Diario #205 (2026-12-18 16:33 UTC, success) generó commit `8bea02b` con 0 artículos (ventanas GDELT 112→114, sin resultados nuevos). Promover Wiki #160 success. GDELT 114 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 9 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-20] routine | sesión 243 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana; Fetch Diario del 2026-12-20 aún no corre. Fetch Diario #206 (2026-12-19 15:38 UTC, success) generó commit `a438e3e` con 0 artículos (ventanas GDELT 114→115, sin resultados nuevos). Promover Wiki #161 success. GDELT 115 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 10 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-20] routine | sesión 244 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Fetch Diario #207 (2026-12-20 15:54 UTC, success) SÍ corrió y generó commit `20b19db` con 0 artículos (ventanas GDELT 115→116, sin resultados nuevos). Promover Wiki #162 success. GDELT 116 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 10 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-21] routine | sesión 245 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana (00:08 UTC); Fetch Diario del 2026-12-21 aún no corre. Fetch Diario #207 (2026-12-20 15:54 UTC, success) generó commit `20b19db` con 0 artículos (ventanas GDELT 115→116). Promover Wiki #163 success. GDELT 116 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 11 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-21] routine | sesión 246 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana (08:08 UTC); Fetch Diario del 2026-12-21 aún no corre. Último Fetch Diario #207 (2026-12-20 15:54 UTC, success) generó commit `20b19db` con 0 artículos (ventanas GDELT 115→116). Promover Wiki #164 success. GDELT 116 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 11 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## [2026-12-21] routine | sesión 247 — diagnóstico
- Pendientes 0 (74/74); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0. Fetch Diario del 2026-12-21 aún NO aparece en GitHub Actions a las 16:08 UTC (último #207, 2026-12-20 15:54 UTC, success, commit `20b19db` con 0 artículos; ventanas GDELT 115→116); retraso respecto al horario habitual, sin evidencia aún de fallo. Promover Wiki #165 success. GDELT 116 ventanas (≥45: rango agotado/sin resultados nuevos); RSS (IICA, La Prensa) sin artículos nuevos. Días sin artículos nuevos: 11 — **umbral de fallo superado**. Acción requerida (humana): ampliar consultas GDELT/fuentes RSS del fetcher.

## 2026-12-22 00:09
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## [2026-12-22] routine | sesión 248 — 1 artículo excluido + diagnóstico
- **NO ingestado (tratado como falso positivo por relevancia no verificable)**: "Panamá y la cosecha de lluvia" (La Prensa, opinión, 2019-06-02, https://www.prensa.com/opinion/Panama-cosecha-lluvia_0_5317718199.html). Es de Panamá, pero el extracto disponible (`full_text: null`) solo habla de la captación de agua de lluvia como técnica antigua (Jordania, Israel), sin mencionar agricultura, ganadería, riego ni productores. No se pudo leer el texto completo: la red de la sesión bloquea prensa.com, y una búsqueda web tampoco lo devolvió. No cumple el criterio "100% sobre agro"; si el texto completo trata uso agrícola, correspondería a `topics/agua_riego.md`. Marcado como procesado en `processed.json` para no bloquear la cola. **Acción requerida (humana)**: leer el artículo y confirmar la exclusión o pedir su ingesta.
- Bug detectado: `python wiki_agro.py mark-ingested <url>` falla con `AttributeError: 'list' object has no attribute 'get'` (`scripts/ingest.py:145`, recorre también la clave `_gdelt_windows`). Se usó `mark-all-ingested --limit 5` (era el único pendiente). No corregido en esta sesión.
- Pendientes 0 (75/75 procesados). Artículos nuevos hoy: 0 — sesión temprana (00:08 UTC); el Fetch Diario del 2026-12-22 aún no corre. Fetch Diario #208 (2026-12-21 19:59 UTC, success) generó commit `d984720` con 1 artículo. Promover Wiki #166 success. GDELT 116 ventanas. Días sin descargas nuevas: 1.

## [2026-12-22] routine | sesión 249 — diagnóstico: causa raíz del backfill estancado
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana (08:08 UTC); el Fetch Diario del 2026-12-22 aún no corre (último #208, 2026-12-21 19:59 UTC, success, commit `d984720`, 1 artículo). Promover Wiki #167 success. GDELT 116 ventanas. Días sin descargas nuevas: 1.
- **Causa raíz (código)**: el workflow diario ejecuta `fetch --no-text`; `fetch_gdelt_batch()` devuelve cada artículo con `summary_raw: ""` y `full_text: None`; `_save()` (`scripts/fetch_news.py:533`) descarta todo artículo sin texto ni resumen. Por tanto **ningún artículo de GDELT puede guardarse**, pero la ventana se marca completada y no se reintenta. Evidencia: 0 de los 75 JSON en `sources/articles/` tienen `gdelt: true`. No se sabe cuántos artículos se perdieron.
- **2015-01-01 → 2017-03-29 nunca se descargó**: esas 9 ventanas terminan en "error de red" en las 6 corridas revisadas (la #208 y las 5 anteriores); en el log de la #208 parte de los fallos son HTTP 403/429. Sin confirmar: GDELT podría además no servir fechas tan antiguas en este endpoint.
- **RSS bloqueado**: en la #208, IICA y La Prensa respondieron 403/429. No es que "no haya artículos nuevos"; el único artículo llegó por la búsqueda web (DDG).
- **Corrige sesiones anteriores**: "rango GDELT agotado / sin resultados nuevos" era incorrecto; ampliar consultas no servirá mientras `_save()` descarte los resultados.
- **Acción requerida (humana)**, no aplicada porque la routine solo modifica `wiki/` y `processed.json`: (1) en `_save()`, para artículos GDELT sin resumen, descargar el texto y si falla guardar solo con título; (2) después, vaciar `_gdelt_windows` en `processed.json` para volver a recorrer las ventanas; (3) corregir `mark-ingested` (`scripts/ingest.py:145`, ver sesión 248).

## [2026-12-22] routine | sesión 250 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — a las 16:11 UTC el Fetch Diario del 2026-12-22 aún no aparece en GitHub Actions (último #208, 2026-12-21 19:59 UTC, success, commit `d984720`, 1 artículo); retraso dentro de lo ya observado, sin evidencia de fallo. Promover Wiki #168 success. GDELT 116 ventanas. Días sin descargas nuevas: 1.
- El descarte de artículos GDELT en `_save()` (sesión 249) sigue presente en `main`; 0 de 75 artículos provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.

## [2026-12-23] routine | sesión 251 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — sesión temprana (00:08 UTC), el Fetch Diario de hoy aún no corre. Días sin descargas nuevas: 2.
- Fetch Diario #209 (2026-12-22 17:46 UTC, success, commit `e5b8d3b`): 0 artículos. En su log: RSS de IICA y La Prensa con 403/429; las 9 ventanas GDELT 2015-01-01 → 2017-03-29 fallaron otra vez por red; la única ventana nueva (2026-12-17 → 2026-12-21) devolvió 0 resultados. GDELT 117 ventanas.
- El descarte de artículos GDELT en `_save()` (sesión 249) sigue presente en `main`; 0 de 75 artículos provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.

## [2026-12-23] routine | sesión 252 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — a las 08:08 UTC el Fetch Diario de hoy aún no corre (último #209, 2026-12-22 17:46 UTC, success, 0 artículos). Promover Wiki #170 success. GDELT 117 ventanas. Días sin descargas nuevas: 2.
- Verificado de nuevo: `_save()` (`scripts/fetch_news.py:533`) sigue descartando artículos GDELT; 0 de 75 provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.

## [2026-12-23] routine | sesión 253 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — a las 16:08 UTC el Fetch Diario de hoy aún no aparece en GitHub Actions (último #209, 2026-12-22 17:46 UTC, success, 0 artículos); retraso dentro de lo ya observado. Promover Wiki #171 success. GDELT 117 ventanas. Días sin descargas nuevas: 2.
- Verificado de nuevo: `_save()` (`scripts/fetch_news.py:533`) sigue descartando artículos GDELT; 0 de 75 provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.

## [2026-12-24] routine | sesión 254 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (sesión a las 00:08 UTC). Días sin descargas nuevas: 3 — **umbral de fallo alcanzado**. GDELT 117 ventanas.
- El fetch sí corrió: #210 (2026-12-23 17:40 UTC, success, sin commit, 0 artículos). En su log: RSS de IICA y La Prensa bloqueados (403/429), DDG "No results found", consultas GDELT bloqueadas o con error de red.
- Sigue abierto el descarte de artículos GDELT en `_save()` (sesión 249). **Acción requerida (humana)**: aplicar los tres arreglos propuestos allí.

## [2026-12-24] routine | sesión 255 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — a las 08:08 UTC el Fetch Diario de hoy aún no corre (último #210, 2026-12-23 17:40 UTC, success, sin commit, 0 artículos). Días sin descargas nuevas: 3 — **umbral de fallo alcanzado**. GDELT 117 ventanas.
- Verificado de nuevo: `_save()` (`scripts/fetch_news.py`) sigue descartando artículos GDELT; 0 de 75 provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.

## [2026-12-24] routine | sesión 256 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — a las 16:08 UTC el Fetch Diario de hoy aún no aparece en GitHub Actions (último #210, 2026-12-23 17:40 UTC, success, sin commit, 0 artículos); retraso dentro de lo ya observado. Promover Wiki de las 08:09 UTC success. Días sin descargas nuevas: 3 — **umbral de fallo alcanzado**. GDELT 117 ventanas.
- Verificado de nuevo: `_save()` (`scripts/fetch_news.py`) sigue descartando artículos GDELT; 0 de 75 provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.

## [2026-12-25] routine | sesión 257 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 (sesión a las 00:08 UTC; el Fetch Diario de hoy aún no corre). Días sin descargas nuevas: 4 — **umbral de fallo superado**. GDELT 118 ventanas.
- El fetch de ayer sí corrió: #211 (2026-12-24 17:29 UTC, success, commit `844d3ff`, 0 artículos). En su log: RSS de IICA y La Prensa bloqueados (403/429); DDG sin artículos nuevos; las 9 ventanas GDELT 2015-01-01 → 2017-03-29 fallaron otra vez (error de red, 3 con 403/429); la ventana nueva (2026-12-17 → 2026-12-23) devolvió 0 resultados.
- Verificado de nuevo: `_save()` (`scripts/fetch_news.py:533`) sigue descartando artículos GDELT; 0 de 75 provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.

## [2026-12-25] routine | sesión 258 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — a las 08:08 UTC el Fetch Diario de hoy aún no corre (último #211, 2026-12-24 17:29 UTC, success, 0 artículos). Promover Wiki de las 00:09 UTC success. Días sin descargas nuevas: 4 — **umbral de fallo superado**. GDELT 118 ventanas.
- Verificado de nuevo: `_save()` (`scripts/fetch_news.py:533`) sigue descartando artículos GDELT; 0 de 75 provienen de GDELT. **Acción requerida (humana)**: aplicar los tres arreglos propuestos en la sesión 249.
- Hay 107 PRs abiertos, en su mayoría borradores de la routine cuyo contenido ya llega a `main` vía Promover Wiki; conviene cerrarlos (no se cerró ninguno).

## [2026-12-25] routine | sesión 259 — diagnóstico
- Pendientes 0 (75/75 procesados); sin ingesta ni falsos positivos. Artículos nuevos hoy: 0 — a las 16:09 UTC el Fetch Diario programado aún no corre en `main` (último #211, 2026-12-24 17:29 UTC, success, 0 artículos). Promover Wiki de las 08:09 UTC success. Días sin descargas nuevas: 4 — **umbral de fallo superado**. GDELT 118 ventanas.
- **Novedad**: el PR #421 (borrador, rama `claude/fix-fetch-pipeline`) propone el arreglo del fetch. Según su descripción, GDELT se consultaba con `PA` (código FIPS de Paraguay; Panamá es `PM`) y `_save()` descartaba los artículos por no traer texto. La corrida manual de prueba #212 (16:05 UTC, sobre esa rama) seguía en curso al cerrar esta sesión; su resultado no se verificó aquí.
- **Acción requerida (humana)**: revisar el resultado de #212 y, si trae artículos, mergear el PR #421. Los RSS de IICA y La Prensa (403/429) quedan fuera de ese arreglo.

## 2026-12-26 00:10
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-26] routine | sesión 260 — ingesta de 5 artículos
- **5 ingestados, 0 falsos positivos en el lote.** Pendientes: 32 → 27.
  - 2026-09-29 Panamá América — plan de emergencia de $8.2M ante El Niño → cambio_climatico, agua_riego, ganaderia_bovina, mida
  - 2026-10-01 Panamá América — arroceros exigen riego y semillas resistentes → arroz, agua_riego, cambio_climatico
  - 2026-10-16 Crítica — renovación de 10 ha de café robusta en Colón → cafe_cacao, mida
  - 2026-11-12 Día a Día — créditos suplementarios para MIDA, BDA e IMA → credito_financiamiento, subsidios_programas, bda, ima
  - 2026-12-15 Crítica — Marruecos donará 2,000 t de fertilizantes → subsidios_programas, tecnologia_innovacion, mida
- **Fetch recuperado**: con el PR #421 mergeado, la corrida programada del 2026-12-25 17:26 UTC (success, commit `b0ef538`) trajo 32 artículos, los primeros procedentes de GDELT. Artículos nuevos hoy (2026-12-26): 0; a las 00:08 UTC el Fetch Diario de hoy aún no corre. Días sin descargas nuevas: 1.
- Ventanas GDELT v2: 1 de ~40 (2026-09-20 → 2026-12-19). Siguen bloqueados (403/429) los RSS de IICA y La Prensa; DDG sin resultados.
- **Pendientes a revisar antes de ingestar** (solo por el título, posible falso positivo): árboles de Navidad naturales (Crítica, 2026-11-08), trabajador bananero hallado muerto (Crítica, 2026-11-25), Mulino y el Foro Económico Mundial (Panamá América, 2026-10-23), donaciones de World of Coffee (Crítica y La Prensa, 2026-10-18).
- Las tres notas sobre moscas estériles (2026-09-21 ×2 y 2026-10-16) cubren hechos relacionados: comprobar duplicados al ingestar.
- Mantenimiento: enlace roto corregido en `entities/mida.md`; referencias redundantes recortadas en `arroz.md` y `cambio_climatico.md`. `entities/mida.md` (~1,700 palabras) supera el máximo de 800: conviene dividirla.

## 2026-12-26 08:10
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-26] routine | sesión 261 — ingesta de 5 artículos
- **5 ingestados, 0 falsos positivos en el lote.** Pendientes: 27 → 22.
  - 2026-09-30 Crítica — café robusta en Quebrada Bonita, Colón → cafe_cacao, mida. Es la misma visita que la nota del MIDA del 2026-09-30, ya ingestada solo con extracto; se fusionaron en un único hecho en los temas.
  - 2026-10-01 Panamá América — BDA recupera $22.8M y se transforma en IFA → credito_financiamiento, politicas_agropecuarias, bda
  - 2026-10-16 La Estrella — 961 intercepciones de insectos en importaciones → plagas_enfermedades, comercio_exterior, mida
  - 2026-11-25 La Estrella — Isla Cañas tras el terremoto del 2026-10-09 → azuero, frutas
  - 2026-11-27 Crítica — caminos y pérdida de cosechas en Calobre y Santa Fe → veraguas (**página nueva**), precios_mercados
- **Fetch**: artículos nuevos hoy: 0. A las 08:10 UTC el Fetch Diario de hoy aún no corre (última corrida: 2026-12-25 17:26 UTC, success, 32 artículos). Días sin descargas nuevas: 1. Ventanas GDELT v2: 1 de ~40.
- **Bug detectado (no corregido)**: 5 artículos de La Estrella se guardaron con tildes corruptas («PanamÃ¡»). Causa probable: `scripts/fetch_news.py:115` pasa `resp.text` a trafilatura cuando el servidor no declara el charset; pasar `resp.content` debería resolverlo. El texto sigue siendo legible.
- Siguen por revisar antes de ingestar los posibles falsos positivos listados en la sesión 260.

## 2026-12-26 16:09
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-12-26 16:09
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## 2026-12-26 16:10
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## [2026-12-26] routine | sesión 262 — ingesta de 5 artículos, 2 falsos positivos
- **5 ingestados, 2 excluidos.** Pendientes: 22 → 15.
  - 2026-10-16 La Estrella — primera liberación masiva de moscas estériles → plagas_enfermedades, frutas, chirique, mida
  - 2026-09-21 Mi Diario — anuncio de esa liberación (solo título) → plagas_enfermedades, frutas
  - 2026-10-16 Panamá América — cannabis medicinal en Panamá Pacífico → politicas_agropecuarias, mida
  - 2026-10-19 Crítica — puentes dañados y traslado de arroz → arroz, veraguas
  - 2026-10-22 La Prensa — origen del café de especialidad (solo título) → cafe_cacao
- **FALSOS POSITIVOS (no ingestados, sin página en el wiki)**:
  - 2026-10-18 La Prensa — Cámara de Comercio y Asociación de Cafés Especiales donarán un porcentaje de World of Coffee 2026. Solo título; trata de una donación por el terremoto. La nota de Crítica del mismo día, con texto completo, confirma que el tema es solidaridad y turismo de eventos: aplicar el mismo criterio cuando salga en el lote. https://www.prensa.com/economia/terremoto-en-panama-camara-de-comercio-y-asociacion-de-cafes-especiales-donaran-un-porcentaje-del-world-of-coffee-panama-2026/
  - 2026-09-21 Crítica — Café Presidente llega a Nueva York. Trata de reinserción laboral de exprivadas de libertad (Plan Libertad), no de producción agropecuaria. https://www.critica.com.pa/nacional/cafe-presidente-cruza-fronteras-y-llega-nueva-york-516770
  - Ambos se marcaron como procesados para sacarlos de la cola, por lo que `stats` los suma como «ingestados».
- **Solo título**: `prensa.com` y `midiario.com` no se pudieron abrir desde esta sesión (la política de red bloquea ambos dominios, 403 del proxy). Se registró únicamente lo que dice cada título.
- **Fetch**: artículos nuevos hoy: 0. A las 16:09 UTC el Fetch Diario de hoy aún no aparece en GitHub Actions (cron 11:00 UTC; última corrida: 2026-12-25 17:26 UTC, success, 32 artículos). Está dentro del retraso habitual (hasta ~20 UTC). Días sin descargas nuevas: 1. Ventanas GDELT v2: 1 de ~40.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261) y `entities/mida.md` (~1,770 palabras) y `topics/arroz.md` (~885) por encima de 800 palabras.

## 2026-12-27 00:10
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-27] routine | sesión 263 — ingesta de 5 artículos, 2 excluidos
- **5 ingestados, 2 excluidos.** Pendientes: 15 → 8.
  - 2026-11-25 Crítica — muerte de un trabajador en finca bananera de Changuinola → platano_banano. Es nota de sucesos; se ingestó por la seguridad laboral en fumigación bananera y el reclamo de Sitraibana. Causa sin determinar; se omite el nombre de la persona.
  - 2026-11-25 Panamá América — guandú de Cañaveral a Merca Panamá → veraguas, precios_mercados, mida
  - 2026-11-26 Panamá América — Fenapesca y áreas marinas protegidas → acuicultura_pesca (**página nueva**; el índice ya la enlazaba sin que existiera)
  - 2026-11-28 Panamá América — Comisión EUDR (Decreto Ejecutivo No. 18) → comercio_exterior, cafe_cacao, politicas_agropecuarias, mida
  - 2026-09-27 Crítica — estudiantes de Zootecnia en fincas ovinas y caprinas → tecnologia_innovacion
- **EXCLUIDOS (sin página en el wiki)**:
  - FALSO POSITIVO: 2026-11-08 Crítica — árboles de Navidad naturales. Trata de la importación de pinos ornamentales de Canadá y EE. UU.; no es producción panameña (solo menciona la inspección fitosanitaria del MIDA). https://www.critica.com.pa/nacional/huele-navidad-los-primeros-arboles-naturales-ya-estan-en-panama-519447
  - RELEVANCIA NO VERIFICABLE: 2026-11-06 La Prensa — presión sobre los manglares. Solo título, de enfoque ambiental; `prensa.com` está bloqueado por la política de red de la sesión. https://www.prensa.com/vivir/entre-puertos-cultivos-y-urbanizaciones-la-presion-sobre-los-manglares-panamenos/
  - Ambos se marcaron como procesados para sacarlos de la cola, por lo que `stats` los suma como «ingestados».
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario del 2026-12-27 aún no corre (00:10 UTC). El del 2026-12-26 sí corrió (16:43 UTC, success) pero guardó **0 artículos**. Días sin descargas nuevas: 2. Ventanas GDELT v2: 1 de ~40, sin avance.
- **PROBLEMA EN EL BACKFILL (no corregido, requiere cambio en `scripts/`)**. En esa corrida:
  - Las ventanas 2026-06-21→09-19 y 2026-03-22→06-20 fallaron por 403/429 de GDELT tras 9 y 4 minutos de reintentos.
  - La ventana 2025-12-21→2026-03-21 devolvió **447 artículos y se descartaron todos**: el límite `max_minutes: 15` (`config/sources.yaml:244`) ya había vencido y `iter_gdelt_windows` (`scripts/fetch_news.py`) lo comprueba antes de entregar el primero.
  - Puede repetirse en cada corrida mientras GDELT limite las consultas: las ventanas recientes consumen el tiempo antes de guardar nada.
  - Arreglo propuesto: contar el tiempo de guardado aparte del de consulta (o garantizar un mínimo de artículos por lote) y acotar los reintentos por ventana.
- **Pendientes a revisar antes de ingestar**: Mulino y el Foro Económico Mundial (Panamá América, 2026-10-23), World of Coffee (Crítica, 2026-10-18).
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261); `entities/mida.md`, `topics/arroz.md` y `topics/cambio_climatico.md` por encima de 800 palabras; el índice enlaza páginas inexistentes (cana_azucar, porcicultura, cocle, bocas_del_toro, fao_panama).

## 2026-12-27 08:10
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-12-27 08:10
INGEST: 3 artículos marcados como ingestados por sesión Claude Code

## [2026-12-27] routine | sesión 264 — ingesta de 6 artículos, 2 falsos positivos
- **6 ingestados, 2 excluidos.** Pendientes: 8 → 0. Se procesaron dos lotes (5 + 3) para vaciar la cola.
  - 2026-09-21 La Estrella — anuncio de moscas estériles, proyecto PAN 5031 → plagas_enfermedades, chirique, fao_panama
  - 2026-09-30 Crítica — jamones de las Naviferias 2026 → precios_mercados, ima
  - 2026-10-15 La Estrella — compra de queso nacional → ganaderia_bovina, precios_mercados, ima
  - 2026-10-20 Panamá América — Idalides Calderón, reconocida por la FAO → chirique, seguridad_alimentaria, fao_panama
  - 2026-10-21 Panamá América — liberación de moscas estériles en Potrerillos (mismo hecho que La Estrella, 2026-10-16) → plagas_enfermedades, chirique, fao_panama
  - 2026-10-22 Panamá América — gremios lácteos y la compra de queso → ganaderia_bovina, azuero, precios_mercados, ima
- **Página nueva**: `entities/fao_panama.md`; el índice ya la enlazaba sin que existiera.
- **Conflictos registrados con ambas versiones**: sobreproducción de leche (el IMA la afirma, Anagán la niega); monto de la compra de queso ($300 mil según la denuncia, fondo de B/. 1.5 millones según el IMA); contenido de la bolsa navideña (anuncio de septiembre frente al crédito de noviembre).
- **FALSOS POSITIVOS (no ingestados, sin página en el wiki)**:
  - 2026-10-18 Crítica — World of Coffee donará parte de sus ganancias a la Cruz Roja. Trata de solidaridad y turismo de eventos; mismo criterio que la nota de La Prensa (sesión 262). https://www.critica.com.pa/nacional/world-coffee-panama-donara-parte-de-sus-ganancias-la-cruz-roja-518265
  - 2026-10-23 Panamá América — Mulino y directivos del Foro Económico Mundial. Trata de energía, logística y centros de datos; solo menciona la producción agrícola de pasada. https://www.panamaamerica.com.pa/economia/mulino-se-reune-con-ceo-globales-del-foro-economico-mundial-para-impulsar-inversiones-en-energia-logistica-y-centros-de-datos-1281099
  - Ambos se marcaron como procesados para sacarlos de la cola, por lo que `stats` los suma como «ingestados».
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (última corrida: 2026-12-26 16:43 UTC, success, 0 artículos). Días sin descargas nuevas: 2. Ventanas GDELT v2: 1 de ~40.
- **Sigue sin corregirse** el límite de tiempo que descarta los artículos de GDELT (sesión 263). Con 0 pendientes, si la corrida de hoy vuelve a guardar 0, la próxima sesión no tendrá qué ingestar. Requiere un cambio en `scripts/` y `config/`, fuera del alcance de esta routine.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261); `entities/mida.md`, `topics/arroz.md` y `topics/cambio_climatico.md` por encima de 800 palabras; el índice enlaza páginas inexistentes (cana_azucar, porcicultura, cocle, bocas_del_toro).

## [2026-12-27] routine | sesión 265 — diagnóstico (0 pendientes)
- Pendientes: 0 (107/107 procesados). Sin ingesta ni falsos positivos: la cola quedó vacía en la sesión 264.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre a las 16:08 UTC (las dos últimas corridas empezaron a las 16:43 y 17:26 UTC). Días sin descargas nuevas: 2. Ventanas GDELT v2: 1 de ~40 (`20260920_20261219`), sin avance.
- **Causa confirmada en el log de la corrida 51977190370 (2026-12-26)**: dos ventanas GDELT bloqueadas (403/429) consumieron unos 13 de los 15 minutos; la tercera terminó con el plazo vencido y no se guardó nada. IICA y La Prensa también devolvieron 403/429. `scripts/` y `config/` no han cambiado desde el PR #421 y no hay un PR abierto reciente que lo corrija.
- **Requiere intervención humana**: el arreglo (sesión 263) consiste en acotar los reintentos por ventana y no descartar un lote ya descargado, en `iter_gdelt_windows` (`scripts/fetch_news.py:463`). Alternativa rápida: subir `max_minutes` en `config/sources.yaml:244`.

## 2026-12-28 00:10
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## 2026-12-28 00:10
INGEST: 1 artículos marcados como ingestados por sesión Claude Code

## [2026-12-28] routine | sesión 266 — ingesta de 4 artículos, 2 excluidos
- **4 ingestados, 2 excluidos.** Pendientes: 6 → 0. Se procesaron dos lotes (5 + 1) para vaciar la cola.
  - 2026-03-04 Día a Día — designación del viceministro Rincón Stanziola (mismo hecho que La Prensa, 2026-03-03) → politicas_agropecuarias, mida
  - 2026-03-05 Crítica — Conferencia Regional de la FAO → seguridad_alimentaria, comercio_exterior, fao_panama, mida
  - 2026-03-13 Crítica — acuerdo de genética ganadera con la USLGE → ganaderia_bovina, tecnologia_innovacion, mida
  - 2026-03-22 Panamá América — primera cosecha de miel de manglar → tecnologia_innovacion, idiap
- **EXCLUIDOS (sin página en el wiki)**:
  - FALSO POSITIVO: 2026-03-22 Crítica — gemelas que cumplen 15 años. Historia familiar; solo menciona que la madre murió trabajando en la cosecha de arroz. https://www.critica.com.pa/nacional/se-quedaron-sin-mama-cuando-tenian-1-mes-hoy-llegan-los-15-con-fuerza-506517
  - RELEVANCIA NO VERIFICABLE: 2026-03-20 La Prensa — columna de opinión sobre Chiriquí. Solo título; `prensa.com` está bloqueado por la política de red de la sesión. Una búsqueda web sugiere que trata del regionalismo chiricano y el desarrollo, no de agro en concreto. https://www.prensa.com/opinion/chiriqui-donde-el-orgullo-se-siembra-y-la-resiliencia-se-cosecha/
  - Ambos se marcaron como procesados para sacarlos de la cola, por lo que `stats` los suma como «ingestados».
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (00:10 UTC). El del 2026-12-27 (17:12 UTC, corrida 52143149812, success, commit `545f79a`) guardó **6 artículos**. Días sin descargas nuevas: 1. Ventanas GDELT v2: 1 de ~40, sin avance.
- **El límite de tiempo sigue sin corregirse**: las ventanas 2026-06-21→09-19 y 2026-03-22→06-20 volvieron a bloquearse (403/429) y consumieron unos 8 de los 15 minutos. La ventana 2025-12-21→2026-03-21 solo tuvo unos 3 minutos para guardar, y muchas descargas fallaron con 403/429. Sigue abierta y se reintentará. Requiere un cambio en `scripts/` o `config/` (ver sesiones 263 y 265).
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261); `entities/mida.md`, `topics/arroz.md` y `topics/cambio_climatico.md` por encima de 800 palabras; el índice enlaza páginas inexistentes (cana_azucar, porcicultura, cocle, bocas_del_toro).

## [2026-12-28] routine | sesión 267 — diagnóstico (0 pendientes)
- Pendientes: 0 (113/113 procesados). Sin ingesta ni falsos positivos: la cola quedó vacía en la sesión 266.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre a las 16:08 UTC. Está programado a las 11:00 UTC, pero las tres últimas corridas empezaron entre las 16:43 y las 17:26 UTC. La última (2026-12-27 17:12 UTC, success) guardó 6 artículos, ya procesados. Días sin descargas nuevas: 1. Ventanas GDELT v2: 1 de ~40 (`20260920_20261219`), sin avance.
- **Requiere intervención humana**: `scripts/` y `config/` no han cambiado desde el PR #421, así que sigue el límite de tiempo que frena el backfill (sesiones 263, 265 y 266).

## 2026-12-29 00:10
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-29] routine | sesión 268 — ingesta de 5 artículos
- **5 ingestados, 0 falsos positivos.** Pendientes: 24 → 19 (118/137 procesados).
  - 2026-08-27 Crítica — ANAGAN Panamá Oeste pide fondos de emergencia → ganaderia_bovina, agua_riego, anagan, mida
  - 2026-09-03 Crítica — MIDA expone B/. 8.21 millones ante El Niño → agua_riego, cambio_climatico, platano_banano, mida
  - 2026-09-04 La Estrella — proyección de −15-20% en arroz y fideicomiso de $80 millones → cambio_climatico, arroz, hortalizas, mida
  - 2026-09-09 Panamá América — bancos forrajeros en Coclé → ganaderia_bovina, cambio_climatico, mida
  - 2026-09-10 Panamá América — registro de arroceros en Tonosí → arroz, subsidios_programas, azuero, mida
- **Página nueva**: `entities/anagan.md` (también en el índice, sección Gremios).
- `topics/arroz.md` y `topics/cambio_climatico.md` se condensaron y ya cumplen el máximo de 800 palabras (sin contar el frontmatter).
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (00:10 UTC). El del 2026-12-28 (21:16 UTC, corrida 52387246979, success, commit `c9f51d0`) guardó **24 artículos** de la ventana 2026-06-21 → 2026-09-19. Días sin descargas nuevas: 1.
- **Ventanas GDELT v2**: 1 de ~40, sin avance. La consulta de esa ventana tardó unos 9.5 minutos y dejó unos 3.5 para descargar antes de agotar el tiempo. RSS de IICA y La Prensa: bloqueados (403/429). El límite de tiempo sigue sin corregirse (sesiones 263 y 265); requiere un cambio en `scripts/` o `config/`.
- **Revisar con cuidado en la próxima ingesta**: por el título, varios de los 19 pendientes podrían no ser de agro (p. ej. «Desconectarán suministro eléctrico…», 2026-09-04, y «Cobre Emprende», 2026-08-28).
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261; también en el del 2026-09-04); `entities/mida.md` muy por encima de 800 palabras; el índice enlaza páginas inexistentes (cana_azucar, porcicultura, cocle, bocas_del_toro).

## 2026-12-29 08:09
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-29] routine | sesión 269 — ingesta de 5 artículos
- **5 ingestados, 0 falsos positivos.** Pendientes: 19 → 14 (123/137 procesados).
  - 2026-08-28 Crítica — Marco de Programación FAO-Panamá 2026-2030 → seguridad_alimentaria, fao_panama
  - 2026-08-28 Crítica — crédito de B/. 22.1 millones al IMA para arroz nacional → arroz, subsidios_programas, ima. La nota cubre también partidas ajenas al agro; solo se registró la del IMA
  - 2026-08-28 Panamá América — café panameño en el mercado local → cafe_cacao
  - 2026-08-28 Panamá América — Café Tulú (Penonomé) y capital semilla → cafe_cacao. Se verificó el texto completo: trata de un caficultor de Coclé. Tono promocional hacia Cobre Panamá, señalado en el resumen
  - 2026-08-29 Día a Día — plátano en tres bolillos en Nuevo Tonosí, Colón → platano_banano, mida
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (08:08 UTC; las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-28 21:16 UTC, success) guardó 24. Días sin descargas nuevas: 1. Ventanas GDELT v2: 1 de ~40, sin avance; el límite de tiempo sigue sin corregirse (sesiones 263 y 265).
- La tabla «Estado Actual» de `metrics.md` seguía con las cifras del 2026-12-28; se puso al día.
- **Revisar con cuidado en la próxima ingesta**: por el título, «428 jóvenes de Darién… Mi Primer Empleo» y «Desconectarán suministro eléctrico…» podrían no ser de agro.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261); `entities/mida.md` muy por encima de 800 palabras; el índice enlaza páginas inexistentes (cana_azucar, porcicultura, cocle, bocas_del_toro).

## 2026-12-29 16:10
INGEST: 6 artículos marcados como ingestados por sesión Claude Code

## [2026-12-29] routine | sesión 270 — ingesta de 5 artículos, 1 falso positivo
- **5 ingestados, 1 excluido.** Pendientes: 14 → 8 (129/137 procesados).
  - 2026-08-27 Día a Día — Mi Primer Empleo Agro, 428 jóvenes → darien_comarca, subsidios_programas. La sesión 269 dudaba del título; el texto completo confirma que es un programa agropecuario
  - 2026-09-07 La Estrella — bancos forrajeros en Aguadulce → ganaderia_bovina. Parece la misma jornada que la nota de Panamá América del 2026-09-09; se enlazaron para no contarla dos veces
  - 2026-09-07 Panamá América — fin del control de precios → precios_mercados, ima
  - 2026-09-11 Crítica — capacitación en café robusta en Buena Vista (Colón) → cafe_cacao
  - 2026-09-11 Día a Día — préstamo de CAF por $500 millones al Banco Nacional → credito_financiamiento. El titular lo atribuye al agro, pero el texto le asigna al menos la mitad
- **FALSO POSITIVO**: 2026-09-06 Panamá América — inseguridad alimentaria en Centroamérica. Los datos son de Guatemala, Honduras, El Salvador y Nicaragua; Panamá solo aparece como ruta migratoria. Se marcó como procesado para sacarlo de la cola, por lo que `stats` lo suma como «ingestado». https://www.panamaamerica.com.pa/sociedad/alimentos-en-riesgo-en-centroamerica-el-nino-amenaza-66-millones-de-personas-1266008
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (16:08 UTC; las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-28 21:16 UTC, success) guardó 24. Días sin descargas nuevas: 1. Ventanas GDELT v2: 1 de ~40, sin avance; el límite de tiempo sigue sin corregirse (sesiones 263 y 265).
- **Próxima ingesta** (texto ya leído): «Desconectarán suministro eléctrico…» (Crítica, 2026-09-04) es un falso positivo: trata del servicio eléctrico de Puerto Armuelles y el MIDA solo es dueño del medidor. «Los Pozos exige… carretera y puente» (Día a Día, 2026-09-09) es dudoso: es sobre todo vial. «IMA comprará mil cerdos» permitiría crear `topics/porcicultura.md`, que el índice enlaza y no existe.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261); `entities/mida.md` muy por encima de 800 palabras (no se amplió en esta sesión); el índice enlaza páginas inexistentes (cana_azucar, porcicultura, cocle, bocas_del_toro).

## 2026-12-30 00:10
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-30] routine | sesión 271 — ingesta de 5 artículos, 1 falso positivo
- **5 ingestados, 1 excluido.** Pendientes: 8 → 2 (135/137 procesados).
  - 2026-08-28 Crítica — vado destruido en el río Parita, Chumical (Herrera) → azuero. Es una nota vial, pero documenta el efecto en ñame, otoe, yuca y reses
  - 2026-08-28 La Estrella — Marco de Programación FAO-Panamá → seguridad_alimentaria, fao_panama. Mismo hecho que la nota de Crítica de ese día; se enlazaron para no contarlo dos veces
  - 2026-08-31 Crítica — el IMA comprará mil cerdos → porcicultura, ima
  - 2026-09-02 La Estrella — entrevista a Rene Orellana (FAO) → seguridad_alimentaria, agua_riego, fao_panama. Da por hecha la firma del marco
  - 2026-09-10 La Estrella — Copernicus para monitoreo agropecuario → tecnologia_innovacion. Se adelantó en la cola para completar los 5
- **FALSO POSITIVO**: 2026-09-04 Crítica — corte eléctrico en Puerto Armuelles. Trata del servicio eléctrico de usuarios urbanos; el MIDA solo es dueño del medidor. Se marcó como procesado para sacarlo de la cola, por lo que `stats` lo suma como «ingestado». https://www.critica.com.pa/nacional/desconectaran-suministro-electrico-usuarios-de-puerto-armuelles-desde-el-30-515831
- **Página nueva**: `topics/porcicultura.md` (el índice ya la enlazaba y no existía).
- **Discrepancias registradas**: subalimentación de 4.7% (FAO) frente al 5.5% citado por el ministro en marzo; vigencia del marco FAO de cuatro o cinco años según la nota.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (00:10 UTC). El del 2026-12-29 (18:25 UTC, corrida 52585413923, success, commit `ea2b7a0`) guardó **0**: RSS de IICA y La Prensa bloqueados (403/429), DDG sin resultados y GDELT bloqueado (403/429) en las ventanas 2026-06-21→09-19 y 2026-03-22→06-20. En 2025-12-21→2026-03-21 se agotó el tiempo sin guardar nada. Días sin descargas nuevas: 2; **el 2026-12-31 se alcanza el umbral de fallo (3)** si la corrida de hoy guarda 0.
- **Ventanas GDELT v2**: 1 de ~40, sin avance. El límite de tiempo sigue sin corregirse (sesiones 263 y 265); requiere un cambio en `scripts/` o `config/`.
- **Próxima ingesta** (texto ya leído): «Seis empresas pujan… caminos agrícolas» (Panamá América, 2026-09-09) es válido: 5.195 km de caminos de producción en Herrera. «Los Pozos exige… carretera y puente» (Día a Día, 2026-09-09) es dudoso: es sobre todo vial y solo menciona de paso a ganaderos y productores.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261; también en los tres de hoy); `entities/mida.md` muy por encima de 800 palabras (no se amplió); el índice enlaza páginas inexistentes (cana_azucar, cocle, bocas_del_toro).

## 2026-12-30 08:09
INGEST: 2 artículos marcados como ingestados por sesión Claude Code

## [2026-12-30] routine | sesión 272 — ingesta de 1 artículo, 1 falso positivo
- **1 ingestado, 1 excluido.** Pendientes: 2 → 0 (137/137 procesados). No se llegó a 5 porque la cola solo tenía 2.
  - 2026-09-09 Panamá América — licitación de 5.195 km de caminos de producción en Herrera → azuero
- **FALSO POSITIVO**: 2026-09-09 Día a Día — carretera Los Pozos-Macaracas. Es un reclamo vial y comunitario (también agua potable, colegio y turismo); ganaderos y productores solo se mencionan como usuarios, sin datos agropecuarios. A diferencia de la nota de Chumical (2026-08-28), no documenta efectos en ningún rubro. Se marcó como procesado para sacarlo de la cola, por lo que `stats` lo suma como «ingestado». https://www.diaadia.com.pa/el-pais/los-pozos-exige-atencion-urgente-para-rehabilitar-carretera-y-puente-791520
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (08:08 UTC; las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-29 18:25 UTC, success) guardó 0. Días sin descargas nuevas: 2; **mañana se alcanza el umbral de fallo (3)** si la corrida de hoy guarda 0.
- **Ventanas GDELT v2**: 1 de ~40, sin avance. Con la cola vacía, no habrá qué ingestar hasta que el fetch guarde artículos. El límite de tiempo sigue sin corregirse (sesiones 263 y 265); **requiere intervención humana** en `scripts/` o `config/`.
- Se agregó a la tabla de sesiones de `metrics.md` la fila de la sesión 271, que faltaba.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261); `entities/mida.md` muy por encima de 800 palabras; el índice enlaza páginas inexistentes (cana_azucar, cocle, bocas_del_toro).

## [2026-12-30] routine | sesión 273 — diagnóstico (0 pendientes)
- Pendientes: 0 (137/137 procesados). Sin ingesta ni falsos positivos: la cola quedó vacía en la sesión 272. No se ejecutó `mark-all-ingested` porque no había lote.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre a las 16:08 UTC (las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-29 18:25 UTC, corrida 52585413923, success) guardó 0. Días sin descargas nuevas: 2 (último: 2026-12-28); **mañana se alcanza el umbral de fallo (3)** si la corrida de hoy guarda 0.
- **Ventanas GDELT v2**: 1 de ~40 (`20260920_20261219`), sin avance. El límite de tiempo sigue sin corregirse (sesiones 263 y 265); **requiere intervención humana** en `scripts/fetch_news.py` o `config/sources.yaml`.

## 2026-12-31 00:09
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-31] routine | sesión 274 — ingesta de 5 artículos, 2 falsos positivos
- **5 ingestados, 2 excluidos.** Pendientes: 14 → 7 (144/151 procesados).
  - 2026-02-05 Mi Diario — plan para el cacao en expo de café en Chiriquí → cafe_cacao. **Solo título**: la red de esta sesión no permite abrir el sitio
  - 2026-02-08 Panamá América — sandía y melón de Herrera a Europa → frutas, comercio_exterior, azuero
  - 2026-02-10 La Estrella — sobreabastecimiento de arroz y sospecha de contrabando → arroz, precios_mercados
  - 2026-02-10 Panamá América — FLAR y semilla certificada de arroz → arroz, tecnologia_innovacion. Se adelantó en la cola para completar los 5
  - 2026-02-11 La Estrella — segunda nota sobre la misma reunión arrocera → arroz, precios_mercados. También adelantada; se enlazó con la primera para no contar el hecho dos veces
- **FALSOS POSITIVOS** (mismo hecho, dos medios): estafas con mascotas supuestamente retenidas en Tocumen. El MIDA solo aparece como institución suplantada; no hay contenido agropecuario. Se marcaron como procesados para sacarlos de la cola, por lo que `stats` los suma como «ingestados».
  - https://www.critica.com.pa/nacional/cuarentena-agropecuaria-del-mida-alerta-sobre-estafas-504169
  - https://www.laestrella.com.pa/panama/nacional/mida-advierte-sobre-fraude-que-usa-mascotas-retenidas-para-enganar-a-victimas-NL19749501
- **Discrepancias registradas**: las notas de La Estrella citan 9,000 ha para más de 6 millones de quintales (inverosímil; probable error por 90,000) y las fechan una en «el año pasado» y otra en 2023. La cifra no se llevó a los topics.
- **`topics/arroz.md` compactado** por el límite de 800 palabras: se unieron los datos de siembra 2022-2023, el caso Lozada pasó a Referencias y se quitaron líneas repetidas o sin fuente (costos, dependencia de importaciones, variedades de ciclo corto) y el detalle de 79,600 ha en secano.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (00:08 UTC). El del 2026-12-30 (18:11 UTC, corrida 52810160412, success, commit `5b6ad84`) guardó **14**, todos de febrero de 2026. No se alcanzó el umbral de fallo; días sin descargas nuevas: 1. RSS de IICA y La Prensa bloqueados (403/429), igual que GDELT en las ventanas 2026-06-21→09-19 y 2026-03-22→06-20.
- **Ventanas GDELT v2**: 1 de ~40, sin avance. La ventana 2025-12-21→2026-03-21 devolvió 447 resultados, pero llegó a los 12 minutos de corrida y solo quedaron unos 3 para descargar. Las dos ventanas bloqueadas consumieron unos 7 minutos antes. **Requiere intervención humana** en `scripts/fetch_news.py` o `config/sources.yaml` (sesiones 263 y 265).
- **Próxima ingesta** (texto ya leído): válidos «cebolla importada» (Crítica, 02-22) y «Tienda del Pueblo» (Panamá América, 02-18). «Operación Vértice» (Día a Día) y «peculado en proyecto de cacao» (Telemetro, solo título), ambos del 02-20, parecen el mismo caso: lesión de más de 650 mil dólares al ISA. «Bambú en Coclé del Norte» (Crítica, 02-22) es dudoso: sobre todo ambiental. Las dos columnas de La Prensa (02-21 y 02-25) son solo título.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261; también en los de hoy); `entities/mida.md` muy por encima de 800 palabras (no se amplió); el índice enlaza páginas inexistentes (cana_azucar, cocle, bocas_del_toro).

## 2026-12-31 08:09
INGEST: 5 artículos marcados como ingestados por sesión Claude Code

## [2026-12-31] routine | sesión 275 — ingesta de 6 artículos, 1 falso positivo
- **6 ingestados, 1 excluido.** Pendientes: 7 → 0 (151/151 procesados). El lote era de 5; se añadieron los 2 restantes para vaciar la cola.
  - 2026-02-18 Panamá América — Tienda del Pueblo en Alcalde Díaz y venta de poroto de Los Pozos → ima, azuero
  - 2026-02-20 Día a Día — Operación Vértice, supuesta lesión al ISA por un proyecto de cacao → cafe_cacao, credito_financiamiento
  - 2026-02-20 Telemetro — funcionario detenido por peculado en proyecto de cacao → cafe_cacao. **Solo título**; se enlazó con la anterior como posible mismo caso, sin confirmar
  - 2026-02-21 La Prensa — columna sobre la tierra agrícola en Herrera → azuero. **Solo título**
  - 2026-02-22 Crítica — productores piden retirar la cebolla importada → hortalizas, precios_mercados, azuero
  - 2026-02-25 La Prensa — columna sobre cultivos y desarrollo → **solo título**; no se actualizó ningún tema porque no dice qué cultivos trata
- **Solo título**: se intentó abrir las tres URL, pero la red de esta sesión no permite acceder a prensa.com ni a telemetro.com.
- **FALSO POSITIVO**: 2026-02-22 Crítica — proyecto de bambú en Coclé del Norte. Participa la Unidad Agroambiental del MIDA, pero trata de conservación de cuenca (agua, erosión, carbono), sin producción agropecuaria. Se marcó como procesado para sacarlo de la cola, por lo que `stats` lo suma como «ingestado». https://www.critica.com.pa/nacional/cocle-del-norte-apuesta-por-la-conservacion-con-proyecto-de-bambu-504948
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (08:08 UTC; las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-30 18:11 UTC, corrida 52810160412, success) guardó 14. Días sin descargas nuevas: 1.
- **Ventanas GDELT v2**: 1 de ~40 (`20260920_20261219`), sin avance. Con la cola vacía, el avance depende del próximo fetch. El límite de tiempo sigue sin corregirse (sesiones 263, 265 y 274); **requiere intervención humana** en `scripts/fetch_news.py` o `config/sources.yaml`.
- Se separaron en `metrics.md` las filas de las sesiones 273 y 274, que estaban unidas en una sola línea.
- Siguen abiertos: tildes corruptas en artículos de La Estrella (sesión 261); `entities/mida.md` muy por encima de 800 palabras; el índice enlaza páginas inexistentes (cana_azucar, cocle, bocas_del_toro).

## [2026-12-31] routine | sesión 276 — diagnóstico (0 pendientes)
- Pendientes: 0 (151/151 procesados). Sin ingesta ni falsos positivos: la cola quedó vacía en la sesión 275. No se ejecutó `mark-all-ingested` porque no había lote.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre a las 16:08 UTC (las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-30 18:11 UTC, corrida 52810160412, success) guardó 14, ya procesados. Días sin descargas nuevas: 1.
- **Ventanas GDELT v2**: 1 de ~40 (`20260920_20261219`), sin avance. El límite de tiempo sigue sin corregirse (sesiones 263, 265 y 274); **requiere intervención humana** en `scripts/fetch_news.py` o `config/sources.yaml`.

## [2027-01-01] routine | sesión 277 — diagnóstico (0 pendientes)
- Pendientes: 0 (151/151 procesados). Sin ingesta ni falsos positivos. No se ejecutó `mark-all-ingested` porque no había lote.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (00:08 UTC). El del 2026-12-31 sí corrió (18:19 UTC, corrida 53015766290, success) pero guardó **0** y no generó commit. Días sin descargas nuevas: 2; el 2027-01-02 se alcanza el umbral de fallo (3) si la corrida de hoy guarda 0.
- **Causa (log de la corrida)**: mismo fallo que el 2026-12-26. Las ventanas 2026-12-20→12-30, 2026-06-21→09-19 y 2026-03-22→06-20 terminaron bloqueadas (403/429) y consumieron unos 12 de los 15 minutos. La ventana 2025-12-21→2026-03-21 devolvió 447 resultados a las 18:36:47, con el plazo ya vencido, y no se guardó ninguno.
- **Ventanas GDELT v2**: 1 de ~40 (`20260920_20261219`), sin avance.
- **Requiere intervención humana** (sesiones 263, 265 y 274): en `iter_gdelt_windows` (`scripts/fetch_news.py`), acotar los reintentos por ventana y no descartar un lote ya descargado. Alternativa rápida: subir `max_minutes` en `config/sources.yaml:244` (hoy 15; el job admite 45).

## [2027-01-01] routine | sesión 278 — diagnóstico (0 pendientes)
- Pendientes: 0 (151/151 procesados). Sin ingesta ni falsos positivos. No se ejecutó `mark-all-ingested` porque no había lote.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre a las 08:08 UTC (las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-31 18:19 UTC, success) guardó 0. Días sin descargas nuevas: 2; el 2027-01-02 se alcanza el umbral de fallo (3) si la corrida de hoy guarda 0.
- **Ventanas GDELT v2**: 1 de ~40 (`20260920_20261219`), sin avance. Causa y corrección propuesta en la sesión 277; **requiere intervención humana** en `scripts/fetch_news.py` o `config/sources.yaml`.

## [2027-01-01] routine | sesión 279 — diagnóstico (0 pendientes)
- Pendientes: 0 (151/151 procesados). Sin ingesta ni falsos positivos. No se ejecutó `mark-all-ingested` porque no había lote.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre a las 16:08 UTC (verificado en la API de Actions; las últimas corridas empezaron entre las 16:43 y las 21:16 UTC). La última (2026-12-31 18:19 UTC, success) guardó 0. Días sin descargas nuevas: 2; el 2027-01-02 se alcanza el umbral de fallo (3) si la corrida de hoy guarda 0.
- **Ventanas GDELT v2**: 1 de ~40 (`20260920_20261219`), sin avance. Causa y corrección propuesta en la sesión 277; **requiere intervención humana** en `scripts/fetch_news.py` o `config/sources.yaml`.

## [2027-01-02] routine | sesión 280 — ingesta de 9 artículos, 6 falsos positivos
- **9 ingestados, 6 excluidos.** Pendientes: 15 → 0 (166/166 procesados). El lote era de 5; se siguió con los 10 restantes para vaciar la cola. Se usó `mark-ingested <url>` en lugar de `mark-all-ingested`.
  - 2018-09-07 La Prensa — valor de la agricultura familiar → seguridad_alimentaria. Solo extracto
  - 2026-05-27 Día a Día — comisión de alto nivel por El Niño → cambio_climatico, ganaderia_bovina, azuero
  - 2026-05-30 Panamá América — Día de la Papa en Cerro Punta → hortalizas, chirique, idiap
  - 2026-06-02 Panamá América — arroceros contra importaciones excesivas → arroz, precios_mercados, seguridad_alimentaria
  - 2026-06-09 Día a Día — murciélagos hematófagos en Colón → plagas_enfermedades, ganaderia_bovina
  - 2026-06-10 Crítica — importación de 786,000 quintales de arroz → arroz, seguridad_alimentaria, cambio_climatico
  - 2026-06-16 Crítica — tercer inventario de arroz → arroz, seguridad_alimentaria
  - 2026-06-17 Crítica — exportación de piña de La Chorrera → frutas, comercio_exterior. Cifras de 2025 incoherentes entre sí; se registraron con la advertencia
  - 2026-06-17 Mi Diario — fincas-escuela en Veraguas → veraguas, ganaderia_bovina. **Solo título**
- **FALSOS POSITIVOS** (marcados como procesados para sacarlos de la cola, por lo que `stats` los suma como «ingestados»):
  - 2026-05-27 Día a Día y 2026-05-28 Panamá América — muerte por hantavirus en Herrera (mismo caso). Nota de salud pública; la víctima era trabajador agropecuario. https://www.diaadia.com.pa/el-pais/muere-hombre-de-42-anos-por-el-hantavirus-igm-en-herrera-789934 y https://www.panamaamerica.com.pa/sociedad/fallece-agricultor-en-herrera-por-hantavirus-refuerzan-medidas-preventivas-1262146
  - 2026-05-28 Cancillería — memorando Panamá-Israel. Cooperación general; la agricultura solo se menciona en la lista de áreas. https://mire.gob.pa/panama-e-israel-firman-acuerdo-de-cooperacion-en-salud-agua-agricultura-y-tecnologia/
  - 2026-06-09 Crítica — robo a un hombre citado para una compra de equipos agrícolas en Chiriquí. Suceso policial. https://www.critica.com.pa/sucesos/bichos-contactan-hombre-para-comprar-equipos-agricolas-y-le-roban-510647
  - 2026-06-11 Panamá América — rosa de Damasco. Trata de Turquía. https://www.panamaamerica.com.pa/rumbos/rosa-de-damasco-una-joya-natural-repleta-de-aroma-y-tradicion-1262642
  - 2026-06-16 La Prensa — Virreina Internacional de la Ganadería en Colombia. Solo título; certamen, sin contenido agropecuario verificable. https://www.prensa.com/vivir/panamena-se-corona-como-virreina-internacional-de-la-ganaderia-en-colombia/
- **Solo título**: se intentó abrir las dos URL, pero la red de esta sesión no permite acceder a prensa.com ni a midiario.com.
- **Fetch**: artículos nuevos hoy: 0; el Fetch Diario de hoy aún no corre (08:08 UTC). El del 2027-01-01 (18:39 UTC, corrida 53181994406, success) guardó **15**, así que no se alcanzó el umbral de fallo. Días sin descargas nuevas: 1.
- **Ventanas GDELT v2**: 1 de ~40 (`20260920_20261219`), sin avance. La ventana 2026-03-22→06-20 devolvió 528 resultados y el tiempo se agotó antes de terminarla. La 2026-06-21→09-19 quedó bloqueada (403/429) tras consumir casi 6 de los 15 minutos. **Requiere intervención humana**: corrección propuesta en la sesión 277 (`scripts/fetch_news.py` o `max_minutes` en `config/sources.yaml:244`).
- Se condensaron `arroz.md` y `cambio_climatico.md` para acercarlas a las 800 palabras (siguen apenas por encima). Siguen abiertos: `entities/mida.md` muy por encima del límite (no se amplió); el índice enlaza páginas inexistentes (cana_azucar, cocle, bocas_del_toro); tildes corruptas en artículos de La Estrella (sesión 261).
