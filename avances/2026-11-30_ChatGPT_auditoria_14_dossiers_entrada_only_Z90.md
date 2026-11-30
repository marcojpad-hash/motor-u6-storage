# 2026-11-30 — Auditoría de convertibilidad de 14 dossiers a entradas Z90

**Rama:** `alterno/cameo-pesos`  
**Alcance:** evaluar los 14 dossiers elegibles del segundo agente. Charles Darwin queda excluido expresamente hasta el cotejo del custodio.  
**Resultado:** **0/14 entradas completas creadas.** No se escribieron archivos `entradas_solo/<CASE_ID>/entrada.json`, porque los dossiers no contienen los datos necesarios y no es admisible inventarlos.

## Criterio aplicado

El esquema `casos/fabrica/semillas_entrada/entrada_schema_v1.json` y el protocolo `motor/PROTOCOLO_BIOGRAFICO_Z90.md` exigen, entre otros campos:

- Fechas vitales verificables y Z90 calculado como nacimiento + floor(0.9 × días de vida).
- Cortes acumulativos desde nacimiento; el primer cierre coincide con nacimiento y el último con Z90.
- Para cada corte: fecha, ventana, hecho/motivo, vectores P/A/C con tokens del catálogo y pesos 0.60–0.84.
- Evidencia primaria individualizada por corte, con afirmación, `claim_date`, `source_date`, URL y prueba de que ambas fechas no rebasan el cierre.
- `random_seed`, campos Z consistentes y demás metadatos de preparación ciega.

Un dossier con una fuente primaria ancla anterior a Z90 no equivale a una serie de cortes acumulativos ni permite inferir de forma no arbitraria los vectores P/A/C. Tampoco se deben tratar fuentes biográficas secundarias como actas vitales primarias.

## Resultado por sujeto

| Sujeto / Z90 | Estado | Faltantes específicos para crear entrada |
|---|---|---|
| Theodore Roosevelt — 1912-12-29 | NO CREADA | Solo se identifica una carta del 17-dic-1912. Faltan actas primarias individuales de nacimiento y muerte; evidencia primaria fechada para los demás cortes; selección justificada de cortes y hechos; vectores P/A/C por corte. |
| Thomas Alva Edison — 1923-04-30 | NO CREADA | El cuaderno autobiográfico de 1908–1909 es una referencia de colección, no evidencia fechada suficiente para cada corte. Faltan actas vitales primarias, ítems/páginas fechados por corte, hechos acumulativos y P/A/C. |
| Mark Twain — 1902-11-12 | NO CREADA | La primera edición de 1899 y la colección Mark Twain Papers son anclas generales; faltan documentos individualizados por corte, actas vitales primarias, hechos y P/A/C por corte. |
| Ulysses S. Grant — 1879-03-27 | NO CREADA | La referencia LOC describe series amplias (correspondencia, letterbooks y mensajes), sin ítems concretos asignados a cada corte. Faltan actas vitales primarias, evidencia individualizada por corte, hechos y P/A/C. |
| Woodrow Wilson — 1917-05-19 | NO CREADA | Hay un borrador inaugural fechado ca. 05-mar-1917, un solo ancla. Faltan actas vitales primarias, secuencia de evidencia primaria por corte, hechos/motivos y P/A/C. |
| Winston Churchill — 1956-01-19 | NO CREADA | Hansard 18-jun-1940 es un ancla. Las fechas vitales del dossier proceden de fuentes biográficas, no de actas individuales. Faltan registros vitales primarios, evidencia por corte, hechos y P/A/C. |
| Mohandas K. Gandhi — 1940-03-31 | NO CREADA | La carta a Lord Irwin del 02-mar-1930 es un ancla primaria. Las fechas vitales no están sustentadas por actas individuales en el dossier. Faltan actas, evidencia primaria de cada corte, hechos y P/A/C. |
| Frida Kahlo — 1949-10-29 | NO CREADA | La carta a Emmy Lou Packard del 24-oct-1940 requiere identificación archivística primaria precisa; el diario se cita por rango 1944–1954 sin página/fecha concreta. Faltan actas vitales primarias, fuentes por corte, hechos y P/A/C. |
| Diego Rivera — 1950-10-20 | NO CREADA | El acuerdo mural del 15-abr-1940 es un ancla. Fechas vitales sin actas individuales primarias en el dossier. Faltan actas, evidencia primaria por corte, hechos y P/A/C. |
| Claude Monet — 1918-04-27 | NO CREADA | La carta Morgan Library del 18-may-1917 es un ancla. Fechas vitales sin actas individuales primarias en el dossier. Faltan actas, evidencia por corte, hechos y P/A/C. |
| Lev Tolstoy — 1902-08-31 | NO CREADA | La edición de *Resurrección* de 1899 es un ancla. Fechas vitales sin registros primarios individuales en el dossier. Faltan evidencia primaria fechada para cada corte, hechos y P/A/C. |
| Jane Austen — 1813-05-21 | NO CREADA | La primera edición de *Pride and Prejudice* (enero de 1813) es un ancla. Los registros parroquiales de nacimiento y muerte se mencionan como pendientes, no cotejados. Faltan esos registros, evidencia por corte, hechos y P/A/C. |
| Mary Wollstonecraft Shelley — 1845-09-28 | NO CREADA | La carta a Claire Clairmont del 07-jul-1845 es un ancla. Fechas vitales sin registros parroquiales/civiles individuales cotejados. Faltan actas, evidencia primaria por corte, hechos y P/A/C. |
| Alexander Graham Bell — 1915-01-16 | NO CREADA | El cuaderno LOC cubre 1873–1915, pero el rango global no identifica páginas concretas anteriores al corte. Fechas vitales sin actas individuales cotejadas. Faltan páginas/entradas fechadas por corte, actas, hechos y P/A/C. |

## Archivos y recibos

- **Entradas individuales:** ninguno creado. No existe commit ni ruta de entrada que reportar para los 14 sujetos.
- **No se generaron** `random_seed`, vectores P/A/C, hechos ni fechas de corte artificiales.
- **No se ejecutó** `preparar_entrada_solo.py`; sin entradas completas no hay una preparación válida que hacer. Tampoco se importaron semillas Python ni se leyó el archivo de destinos.
- **No se abrió** `custodia/`, desenlaces, C01–C20 ni salidas congeladas.
- **No se ejecutó** el motor ni se alteraron Engine V5, pesos, manifiestos canónicos o candados.

## Siguiente requisito para cada dossier

Completar primero los registros vitales primarios y la cronología de hechos con fuentes primarias concretas. Después construir cortes y P/A/C a partir de un procedimiento explícito y verificable de tokenización. Solo entonces se podrá validar el JSON contra la gate Z90 y preparar la entrada aislada. La unicidad de C01–C20 permanece reservada al cotejo privado del custodio.
