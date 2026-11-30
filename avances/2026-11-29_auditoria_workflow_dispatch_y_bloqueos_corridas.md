# Auditoría de vía de ejecución Motor U7 — 2026-11-29 19:40 CST

**Estado:** CÓDIGO DE WORKFLOW INSPECCIONADO; NINGUNA CORRIDA DISPARADA; 0 RESULT nuevos.

## 1. Workflow correcto identificado

Archivo: `.github/workflows/ejecutar-caso-exploratorio-u7.yml`
Ref: `alterno/cameo-pesos`
Blob SHA: `951f70af7bed79fcc446bc7b333a99ad9c3a0d33`

Este es el workflow compatible con la orden de ejecutar entradas ya preparadas mediante el runner estándar:
- Evento manual: `workflow_dispatch`.
- Inputs obligatorios: `case_file` y `case_id`.
- Restricción de ruta: `casos/ejecuciones_exploratorias/*.json`.
- Comando real: `python -B motor/correr_estandar.py "$INPUT_FILE" "$CASE_ID"`.
- No invoca `casos/fabrica/fabrica.py`, `preparar-z`, semillas Python ni destinos.
- Copia entrada, RESULT, RECIBO, CEB ledger y manifiestos a `/tmp/u7-evidencia`, valida hashes y estado, y sube artefacto `motor-u7-<run_id>-<attempt>` con retención 30 días.
- Rechaza la corrida si falta recibo, manifiesto CEB, ledgers, hashes coincidentes o estado final COMPLETED / COMPLETED_WITH_METADATA_GAP.
- Tiene también trigger push restringido a cambios bajo `casos/ejecuciones_exploratorias/**`, que exige exactamente un JSON modificado.

El workflow regenera los tres manifiestos de paquete del motor antes de ejecutar. No edita el archivo del motor canónico ni el catálogo de patrones; solo podría actualizar los manifiestos si difieren.

## 2. Por qué no se lanzó workflow_dispatch

La integración GitHub disponible para esta sesión permite lectura de workflows/runs y operaciones de contenido del repositorio, pero no expone una acción de escritura para `POST /repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches` (`workflow_dispatch`). La operación `fetch` de GitHub es GET-only. No se hizo una llamada HTTP improvisada ni se simuló un dispatch.

Vía legítima ya existente:
1. completar y validar entrada aislada;
2. ubicar un JSON de entrada final bajo `casos/ejecuciones_exploratorias/<case_id>.json`;
3. invocar `workflow_dispatch` con `case_file` y `case_id` (o, si el contrato operativo lo autoriza, el trigger push existente puede ejecutarse al hacer commit del único JSON final);
4. descargar y auditar el artefacto de Actions.

No se usó el workflow `fabrica-lote-diario.yml`: ejecuta `fabrica.py preparar-z` por defecto, carga semillas y destinos, escribe en main y corre por la ruta que mezcla preparación y desenlaces. Tampoco se usó `fabrica-real-traza.yml`: está fijado a un caso Courbet/F006 y main.

## 3. Estado de los archivos de entrada

- `casos/fabrica/semillas_entrada/` contiene únicamente `README.md` y `entrada_schema_v1.json`; no hay JSON de semillas de F007 ni de los 15 sujetos reservados.
- `casos/fabrica/entradas_solo/` no aparece en el árbol versionado. La ruta entry-only escribe ahí localmente y esa salida está excluida de Git.
- `casos/ejecuciones_exploratorias/` sí contiene JSON de otras personas (por ejemplo, Demis Hassabis, Fei-Fei Li, Frances Arnold, Geoffrey Hinton, Jennifer Doudna, Katalin Karikó, Lisa Su, Tim Berners-Lee, Vint Cerf y Yoshua Bengio). Sus propios archivos los clasifican como exploratorios no ciegos/no calibración o son reintentos. No son los sujetos F007 ni los 15 reservados; no se ejecutaron para no sustituir la orden por casos ajenos.
- El preparador entry-only `casos/fabrica/preparar_entrada_solo.py` solo acepta JSON bajo `casos/fabrica/semillas_entrada/`, valida `freeze = z_trabajo = z90_date`, gate Z90, evidencia primaria por corte, tokens/pesos P/A/C, IDs y sujetos previos; escribe `entradas_solo/<case_id>/entrada.json` y `entrada.sha256`. No crea resultados ni custodia.
- Existe un desajuste de rutas entre el preparador (salida local ignorada `entradas_solo/`) y el workflow runner (entrada requerida versionada en `casos/ejecuciones_exploratorias/`). Debe existir un paso explícito, auditable y permitido de promoción de la entrada validada al path del workflow; no se debe copiar a mano una entrada no validada.

## 4. Motivo exacto por expediente

Ninguno de los 23 expedientes tiene todavía un JSON final de entrada bajo el path que exige el workflow. Ninguno ha pasado el preparador en esta sesión. Además, la unicidad contra C01–C20 requiere sello/cotejo independiente; no se abrió custodia ni desenlaces.

### F007 (8)

| Sujeto | Z90 calculado/provisional | Falta exacta antes de entrada |
|---|---|---|
| Vincent van Gogh | 1886-11-03 | El informe previo es auditoría, no entrada JSON. Incorporar cortes acumulativos P/A/C y evidencia primaria por corte; verificar la reproducción individual del registro de defunción y obtener cotejo custodial. |
| Émile Zola (sustituto) | 1896-06-28 | Referencias de acta de nacimiento reconstituida y defunción individual identificadas, pero faltan inspección/captura de ambos folios; crear cortes P/A/C y entrada; cotejo custodial. |
| Paul Gauguin | 1897-11-08 / 09 | Resolver 7/8-jun-1848 del nacimiento y 8/9-may-1903 de la muerte con los folios individuales; recuperar acta de defunción de Atuona; recalcular Z90; construir cortes P/A/C y entrada; cotejo custodial. |
| Franklin D. Roosevelt | 1938-12-16 | Anuncio de nacimiento y registro oficial contemporáneo de muerte no equivalen a las dos actas vitales individuales; obtener actas/certificados, cortes P/A/C y entrada; cotejo custodial. |
| Charlie Chaplin | 1969-02-10 provisional | Resolver 15/16-abr-1889 (aviso contemporáneo vs autobiografía), localizar registro primario de nacimiento y acta individual suiza de defunción; recalcular si procede; cortes P/A/C y entrada; cotejo custodial. |
| Henry Ford | 1938-11-23 | Hay registro de bautismo/calendario familiar, no ambas actas civiles individuales; obtener registro vital primario individual, cortes P/A/C y entrada; cotejo custodial. |
| Vladimir Lenin | 1918-09-05 | Libro métrico primario de nacimiento localizado; autopsia no sustituye el acta individual de defunción. Obtener acta/certificado de defunción, cortes P/A/C y entrada; cotejo custodial. |
| Pablo Picasso | 1964-02-14 | Nacimiento documentado por acta/bautismo; falta acta individual francesa de defunción de Mougins; cortes P/A/C y entrada; cotejo custodial. |

### 15 sujetos nuevos reservados

| Sujeto | Z90 calculado/provisional | Falta exacta antes de entrada |
|---|---|---|
| Jane Austen | 1813-05-21 | Carta contemporánea y registro parroquial apoyan nacimiento; inscripción funeraria apoya muerte, pero falta folio/signatura de entierro en expediente. Construir cortes P/A/C, JSON de entrada y cotejo custodial. |
| George Orwell | 1945-05-25 | UCL identifica copias certificadas de documentos vitales, pero faltan inspección/transcripción de folios individuales y citas exactas; cortes P/A/C, JSON y cotejo custodial. |
| Virginia Woolf | 1935-04-27 | IR 59/805 es documento fiscal de defunción, no acta; falta fuente primaria individual de nacimiento y certificado/registro de muerte; cortes P/A/C, JSON y cotejo custodial. |
| James Joyce | 1935-02-21 | El índice de nacimiento (Group Registration ID 9997597) no es imagen del acta; falta acta de defunción de Zúrich; cortes P/A/C, JSON y cotejo custodial. |
| Beatrix Potter | 1936-03-26 | Copia del certificado de nacimiento localizada; falta certificado individual de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Thomas Hardy | 1919-04-08 | Índice del bautismo no confirma por sí solo la fecha exacta de nacimiento; falta folio parroquial y acta de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Alfred Nobel | 1890-08-17 | No hay actas individuales primarias localizadas para nacimiento ni defunción; los enlaces actuales son autoridades/biografías secundarias; cortes P/A/C, JSON y cotejo custodial. |
| Pyotr Ilyich Tchaikovsky | 1888-06-30 | Copia del certificado de nacimiento identificada; falta acta/registro primario individual de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Frédéric Chopin | 1845-10-29 | Referencia de acta de nacimiento y entrada del registro parisino reconstituido de defunción localizada; falta inspeccionar folio individual para distinguir fecha de muerte y fecha de registro; cortes P/A/C, JSON y cotejo custodial. |
| Frida Kahlo | 1949-10-29 | La noticia cita el acta de nacimiento, pero no se incorporó imagen oficial; falta acta individual de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Diego Rivera | 1950-10-20 | Se identificó el fondo de libros del Registro Civil de Guanajuato, no el acta individual de nacimiento; falta acta de defunción de CDMX; cortes P/A/C, JSON y cotejo custodial. |
| Mary Shelley | 1845-09-28 | Solo se identificó la serie general de registros parroquiales; falta folio individual de bautismo y acta civil de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Ada Lovelace | 1849-03-17 | Solo se identificó la serie general de registros parroquiales; falta asiento individual de bautismo y acta civil de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Charles Babbage | 1863-10-25 provisional | Discrepancia de año/día de nacimiento sin resolver; solo se identificó referencia a bautismo, falta registro primario que establezca fecha de nacimiento y acta individual de defunción; recalcular Z90, cortes P/A/C, JSON y cotejo custodial. |
| Alexander Graham Bell | 1915-01-16 | Se identificó el catálogo de registros civiles de Nova Scotia, no el folio individual de defunción; falta asiento individual de nacimiento de Edimburgo; cortes P/A/C, JSON y cotejo custodial. |

## 5. Resultado de esta auditoría

- Workflow runner adecuado: **sí existe** (`ejecutar-caso-exploratorio-u7.yml`).
- Workflow de entry-only preparer: **no existe** en `.github/workflows/`.
- Acción de dispatch disponible en la integración GitHub de esta sesión: **no**.
- Entradas finales listas en el path del runner para estos 23 casos: **0**.
- Preparaciones entry-only completadas en esta sesión: **0**.
- Dispatches efectuados: **0**.
- RESULT nuevos: **0**.
- RECIBOS nuevos: **0**.
- CEB/manifest nuevos: **0**.
- No se tocaron `Engine_V5_CANONICO_SOLO.py`, `patterns_final_v14.json`, pesos, locks, destinos ni desenlaces; no se ejecutaron C01–C20 ni el workflow de fábrica.

## 6. Siguiente vía concreta

1. Terminar las fuentes primarias/fechas indicadas por fila.
2. Crear JSON de semillas con todos los campos exigidos por `entrada_schema_v1.json` y la gate Z90; ejecutar el preparador entry-only.
3. Cotejo independiente de C01–C20 y sello del custodio, sin exponer desenlaces al preparador.
4. Promover de forma explícita la entrada validada a `casos/ejecuciones_exploratorias/<case_id>.json` (o ajustar un workflow específico para consumir la salida entry-only, con revisión del contrato).
5. Habilitar una acción GitHub con permiso `actions:write` que haga POST de workflow_dispatch; o utilizar el trigger push ya declarado únicamente cuando el JSON final esté validado y el cambio contenga exactamente un caso.
6. Descargar el artefacto de Actions y verificar RESULT, RECIBO, CEB ledger/manifiesto y hashes antes de declarar cada corrida entregada.

La vía runner existe y es aislada de la fábrica/destinos; los bloqueos concretos son entradas ausentes/no preparadas y falta de capacidad de dispatch desde la integración actual, no una incompatibilidad del workflow estándar.