# F007 — auditoría de reconstrucción biográfica Z90
**Corte:** 2026-11-29 19:14–19:18 CST  
**Rama:** `alterno/cameo-pesos`  
**Estado:** INVESTIGACIÓN PRELIMINAR; NO APTO PARA ENTRY-ONLY NI CORRIDA.

## Alcance y límites
Se leyó estáticamente `casos/fabrica/semillas_lote_F007.py` para identificar sus ocho sujetos. No se importó ni ejecutó ese módulo. No se leyó `destinos_lote_F007.py`, ni se abrió `custodia/`, destinos o desenlaces. No se generaron semillas, entradas ni salidas de motor.

El Z90 se calculó como nacimiento + floor(0.9 × días transcurridos entre nacimiento y muerte), con fechas gregorianas ISO. La fecha de muerte sirve solo para fijar el horizonte; no es evidencia predictiva.

## Reconstrucción temporal preliminar

| Sujeto | Nacimiento | Muerte | Días de vida | 90% (días) | Z90 calculado | Estado documental |
|---|---:|---:|---:|---:|---:|---|
| Vincent van Gogh | 1853-03-30 | 1890-07-29 | 13,635 | 12,271 | **1886-11-03** | Parcial: acta de nacimiento localizada; edición documental reproduce extracto del registro de defunción. |
| Paul Gauguin | 1848-06-07 | 1903-05-08 | 20,057 | 18,051 | **1897-11-08** | Pendiente: localizar y cotejar actas primarias de nacimiento y defunción; la colección civil de Polinesia identifica el repositorio, no el acta individual. |
| Marie Curie | 1867-11-07 | 1934-07-04 | 24,345 | 21,910 | **1927-11-03** | **SUJETO ORIGINAL F007; conservar.** No se ha localizado en esta revisión acta vital individual; la alegación anterior de duplicidad era errónea: el CSV vigente identifica F001_04 como Walt Disney. |
| Franklin D. Roosevelt | 1882-01-30 | 1945-04-12 | 23,082 | 20,773 | **1938-12-16** | Pendiente: la biblioteca presidencial confirma fechas en ficha biográfica, pero no se localizó acta primaria de nacimiento/defunción. |
| Charlie Chaplin | 1889-04-16 | 1977-12-25 | 32,394 | 29,154 | **1969-02-10** | Pendiente: no se localizaron actas primarias de nacimiento y defunción en esta revisión. |
| Henry Ford | 1863-07-30 | 1947-04-07 | 30,566 | 27,509 | **1938-11-23** | Pendiente: no se localizaron actas primarias de nacimiento y defunción en esta revisión. |
| Vladimir Lenin | 1870-04-22 | 1924-01-21 | 19,631 | 17,667 | **1918-09-05** | Pendiente: museo oficial ofrece fechas biográficas, pero no se cotejaron registros civiles/primarios. |
| Pablo Picasso | 1881-10-25 | 1973-04-08 | 33,402 | 30,061 | **1964-02-14** | Pendiente: PARES ofrece autoridad archivística con fechas, no actas primarias de nacimiento y defunción. |

## Fuentes consultadas y alcance real

### Vincent van Gogh
- Acta de nacimiento, registro civil de Zundert, 30-mar-1853, registro 29, West Brabant Archives: https://www.openarchieven.nl/wba:8759da72-f8d9-11df-a690-cd95c1e286e2
- Edición documental de cartas y documentos supervivientes; su aparato documental identifica y reproduce el extracto del registro de defunción del 29-jul-1890: https://vangoghletters.org/vg/documentation.html
- Van Gogh Museum, ficha biográfica de contraste (secundaria): https://www.vangoghmuseum.nl/en/art-and-stories/art/vincent-van-gogh
- Huygens Institute / Van Gogh Museum, edición de correspondencia (documentos primarios transcritos): https://www.huygens.knaw.nl/en/resources/vincent-van-gogh-the-letters-2/

### Paul Gauguin
- Colección de registros civiles de Polinesia Francesa; informa que los originales están en el Tribunal Civil de Papeete, pero no sustituye las actas individuales: https://www.familysearch.org/en/search/collection/2549721
- Ayuntamiento de Punaauia, biografía con fechas (secundaria, no acta): https://www.punaauia.pf/pages-detail/paul-gauguin-a-punaauia/
- Referencia genealógica al antiguo enlace del acta de defunción (el artículo informa que el enlace quedó inactivo; no se acepta como acta verificada): https://www.rfgenealogie.com/infos/polynesie-francaise-l-etat-civil-est-en-ligne

### Marie Curie
- NIST, biografía institucional con fechas (secundaria): https://www.nist.gov/pml/marie-curie-and-nbs-radium-standards/marie-curie-and-nbs-radium-standards-biographies/biography
- National Park Service, biografía institucional con fechas (secundaria): https://home.nps.gov/people/manhattan-project-pioneers-marie-curie.htm
- NIST y National Park Service aportan biografías institucionales, no actas vitales individuales. Mantener a Curie como uno de los ocho originales F007; la revisión del CSV `casos/fabrica/calibracion_acumulada.csv` confirma que F001_04 es Walt Disney, no Marie Curie. No hay base en ese CSV para declarar duplicidad.

### Franklin D. Roosevelt
- FDR Presidential Library, ficha de datos biográficos (secundaria): https://www.fdrlibrary.org/fdr-facts
- FDR Library Digital Collections, repositorio de documentos primarios; no se localizó en esta pasada un acta vital individual: https://www.fdrlibrary.org/digital-collections

### Vladimir Lenin
- V. I. Lenin Museum, ficha biográfica (secundaria): https://lenin.shm.ru/en/main-page/biography/
- Jane Addams Digital Edition, fechas biográficas (secundaria): https://digital.janeaddams.ramapo.edu/items/show/19558

### Pablo Picasso
- PARES, Portal de Archivos Españoles, registro de autoridad biográfica (secundario para fechas vitales): https://pares.cultura.gob.es/ParesBusquedas20/catalogo/autoridad/119816/imprimir
- Catálogo Colectivo de la Red de Bibliotecas de Archivos Estatales (registro de autoridad; secundario): https://www.mcu.es/ccbae/es/consulta_aut/registro.do?id=344734

## Decisión de la compuerta
1. **No preparar entradas todavía.** La reconstrucción temporal es calculable, pero los ocho sujetos requieren completar cotejo de actas y evidencia primaria por corte. Van Gogh es parcial; Marie Curie permanece en F007 y no se ha demostrado duplicidad.
2. La gate Z90 exige fechas completas y evidencia primaria fechada en cada corte, con ventanas acumulativas desde el nacimiento y último cierre exactamente en Z90. Tener un Z90 calculado no equivale a que la entrada sea admisible.
3. Conservar los ocho originales de F007, incluida Marie Curie. La propuesta anterior de sustitución por Émile Zola queda retirada; Zola no forma parte de F007 y solo podría considerarse candidato independiente aparte, sujeto a todos los controles.
4. La unicidad contra el índice privado C01–C20 solo puede certificarla Pecas/custodio; las entradas públicas no exponen la identidad de todos esos sujetos.
5. La custodia debe permanecer separada del preparador. No se crea ni se infiere sellado independiente desde esta sesión.

## Estado de ejecución
- Semillas F007: solo lectura estática para identificar sujetos; **no importadas ni ejecutadas**.
- Destinos F007: no abiertos ni leídos.
- Custodia/desenlaces: no abiertos.
- `preparar_entrada_solo.py`: no ejecutado; no existen entradas Z90 aceptadas en este corte.
- Runner estándar: no ejecutado.
- RESULT / RECIBO / CEB / manifiestos: ninguno generado.
- Corridas nuevas: **0**. n independiente: sin cambio.
- No se modificaron Engine V5, `patterns_final_v14.json`, pesos, candados, FREEZE ni `main`.


## Corrección verificada de cohortes — 2026-11-29
La revisión del CSV vigente `casos/fabrica/calibracion_acumulada.csv` confirma `F001_04 = Walt Disney`. Por tanto, la afirmación anterior de que Marie Curie duplicaba F001_04 era incorrecta y queda expresamente rectificada. La instrucción de trabajo es conservar a Marie Curie en F007. Émile Zola queda fuera del lote F007 como candidato independiente separado, sin asignación ni admisión. La propuesta de John F. Kennedy como sustituto también queda retirada. La unicidad frente a C01–C20 no se certifica aquí ni se abre custodia.
