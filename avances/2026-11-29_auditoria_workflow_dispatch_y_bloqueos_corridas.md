# Auditoría de vía de ejecución Motor U7 — 2026-11-29 19:40 CST

**Estado:** CÓDIGO DE WORKFLOW INSPECCIONADO; NINGUNA CORRIDA DISPARADA; 0 RESULT nuevos.

## Workflow correcto identificado

Archivo: `.github/workflows/ejecutar-caso-exploratorio-u7.yml`
Ref: `alterno/cameo-pesos`
Blob SHA: `951f70af7bed79fcc446bc7b333a99ad9c3a0d33`

Es el workflow apropiado para ejecutar entradas aisladas:
- `workflow_dispatch` requiere `case_file` y `case_id`.
- La entrada debe estar en `casos/ejecuciones_exploratorias/*.json`.
- Ejecuta `python -B motor/correr_estandar.py "$INPUT_FILE" "$CASE_ID"`.
- No importa semillas Python, no carga destinos y no llama a `fabrica.py`.
- Copia entrada, RESULT, RECIBO, CEB ledger y manifiestos; valida hashes y estado; publica artefacto `motor-u7-<run_id>-<attempt>` por 30 días.
- También tiene trigger push para cambios en esa ruta, con exactamente un JSON modificado.
- Regenera tres manifiestos del paquete antes de ejecutar; no modifica el motor canónico ni el catálogo.

## Por qué no se lanzó workflow_dispatch

La integración GitHub disponible para esta sesión permite lectura de Actions y operaciones de contenido, pero no expone la operación POST `/repos/{owner}/{repo}/actions/workflows/{workflow_id}/dispatches` (`workflow_dispatch`). `fetch` es GET-only. No se hizo un POST improvisado ni se simuló un dispatch.

## Estado de las entradas

- `casos/fabrica/semillas_entrada/` contiene solo README y schema; no hay JSON de semillas para F007 ni para los 15 reservados.
- `casos/fabrica/entradas_solo/` no existe en el árbol versionado. El preparador entry-only escribe ahí localmente y esa salida está excluida de Git.
- `casos/ejecuciones_exploratorias/` sí contiene JSON de otros sujetos (Demis Hassabis, Fei-Fei Li, Frances Arnold, Geoffrey Hinton, Jennifer Doudna, Katalin Karikó, Lisa Su, Tim Berners-Lee, Vint Cerf, Yoshua Bengio, etc.); están identificados como exploratorios no ciegos/no calibración o reintentos. No corresponden a F007 ni a los 15 reservados y no se ejecutaron.
- El preparador `casos/fabrica/preparar_entrada_solo.py` solo acepta JSON en `casos/fabrica/semillas_entrada/`; valida `freeze = z_trabajo = z90_date`, gate Z90, evidencia primaria por corte, tokens/pesos P/A/C, IDs y sujetos previos; escribe solo `entradas_solo/<case_id>/entrada.json` y `entrada.sha256`.
- Hay un desajuste entre la salida local ignorada del preparador (`entradas_solo/`) y el path versionado exigido por el workflow runner (`casos/ejecuciones_exploratorias/`). Hace falta una promoción explícita, auditable y permitida de la entrada ya validada.

## Motivo exacto por expediente

Ninguno de los 23 expedientes tiene un JSON final bajo el path que exige el workflow. Ninguno pasó el preparador en esta sesión. La unicidad frente a C01–C20 requiere cotejo y sello independiente; no se abrió custodia ni desenlaces.

### F007 (8)

| Sujeto | Z90 | Falta exacta |
|---|---|---|
| Vincent van Gogh | 1886-11-03 | El archivo actual es auditoría, no entrada JSON. Faltan cortes acumulativos P/A/C con evidencia primaria fechada por corte, verificar el folio individual de defunción y cotejo custodial. |
| Émile Zola (sustituto) | 1896-06-28 | Referencias de nacimiento reconstituido y defunción individual identificadas; faltan inspección/captura de ambos folios, cortes P/A/C, JSON y cotejo custodial. |
| Paul Gauguin | 1897-11-08 / 09 | Resolver 7/8-jun-1848 y 8/9-may-1903 con folios individuales; recuperar acta de Atuona; recalcular Z90; cortes P/A/C, JSON y cotejo custodial. |
| Franklin D. Roosevelt | 1938-12-16 | Anuncio de nacimiento y registro contemporáneo de muerte no son ambas actas vitales individuales; obtener certificados, cortes P/A/C, JSON y cotejo custodial. |
| Charlie Chaplin | 1969-02-10 provisional | Resolver 15/16-abr-1889; localizar registro primario de nacimiento y acta individual suiza de defunción; recalcular si procede; cortes P/A/C, JSON y cotejo custodial. |
| Henry Ford | 1938-11-23 | Hay bautismo y calendario familiar, no ambas actas civiles individuales; obtener registro vital primario individual, cortes P/A/C, JSON y cotejo custodial. |
| Vladimir Lenin | 1918-09-05 | Libro métrico primario de nacimiento localizado; autopsia no sustituye el acta individual de defunción. Obtener acta/certificado, cortes P/A/C, JSON y cotejo custodial. |
| Pablo Picasso | 1964-02-14 | Nacimiento documentado por acta/bautismo; falta acta individual francesa de defunción de Mougins; cortes P/A/C, JSON y cotejo custodial. |

### 15 sujetos nuevos reservados

| Sujeto | Z90 | Falta exacta |
|---|---|---|
| Jane Austen | 1813-05-21 | Carta contemporánea y registro parroquial apoyan nacimiento; inscripción funeraria apoya muerte, pero falta folio/signatura individual en expediente; cortes P/A/C, JSON y cotejo custodial. |
| George Orwell | 1945-05-25 | UCL identifica copias certificadas de documentos vitales; faltan inspección/transcripción de folios y citas exactas; cortes P/A/C, JSON y cotejo custodial. |
| Virginia Woolf | 1935-04-27 | IR 59/805 es documento fiscal, no acta; falta fuente primaria individual de nacimiento y certificado/registro de muerte; cortes P/A/C, JSON y cotejo custodial. |
| James Joyce | 1935-02-21 | Índice de nacimiento (Group Registration ID 9997597), no imagen del acta; falta acta de defunción de Zúrich; cortes P/A/C, JSON y cotejo custodial. |
| Beatrix Potter | 1936-03-26 | Copia del certificado de nacimiento localizada; falta certificado individual de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Thomas Hardy | 1919-04-08 | Índice de bautismo no confirma por sí solo fecha exacta de nacimiento; falta folio parroquial y acta de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Alfred Nobel | 1890-08-17 | No hay actas individuales primarias localizadas para nacimiento ni defunción; enlaces actuales son autoridades/biografías secundarias; cortes P/A/C, JSON y cotejo custodial. |
| Pyotr Ilyich Tchaikovsky | 1888-06-30 | Copia del certificado de nacimiento identificada; falta acta/registro primario individual de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Frédéric Chopin | 1845-10-29 | Referencia de acta de nacimiento y registro parisino reconstituido de defunción; falta inspeccionar folio individual para distinguir fecha de muerte y fecha de registro; cortes P/A/C, JSON y cotejo custodial. |
| Frida Kahlo | 1949-10-29 | Noticia cita el acta de nacimiento, pero falta imagen oficial; falta acta individual de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Diego Rivera | 1950-10-20 | Se identificó el fondo de libros del Registro Civil de Guanajuato, no el acta individual; falta acta de defunción de CDMX; cortes P/A/C, JSON y cotejo custodial. |
| Mary Shelley | 1845-09-28 | Solo se identificó la serie general de registros parroquiales; falta folio individual de bautismo y acta civil de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Ada Lovelace | 1849-03-17 | Solo se identificó la serie general de registros parroquiales; falta asiento individual de bautismo y acta civil de defunción; cortes P/A/C, JSON y cotejo custodial. |
| Charles Babbage | 1863-10-25 provisional | Discrepancia de fecha de nacimiento sin resolver; referencia a bautismo, falta registro primario que fije nacimiento y acta individual de defunción; recalcular Z90, cortes P/A/C, JSON y cotejo custodial. |
| Alexander Graham Bell | 1915-01-16 | Catálogo de registros civiles de Nova Scotia, no folio individual de defunción; falta asiento individual de nacimiento de Edimburgo; cortes P/A/C, JSON y cotejo custodial. |

## Resultado

- Workflow estándar adecuado: **sí existe**.
- Workflow de entry-only preparer: **no existe** en `.github/workflows/`.
- Acción de dispatch disponible en la integración de esta sesión: **no**.
- Entradas finales de estos 23 casos en la ruta exigida: **0**.
- Preparaciones entry-only completadas en esta sesión: **0**.
- Dispatches: **0**.
- RESULT nuevos: **0**.
- RECIBOS nuevos: **0**.
- CEB/manifiestos nuevos: **0**.
- No se tocaron Engine canónico, catálogo, pesos, locks, destinos ni desenlaces; no se ejecutaron C01–C20 ni el workflow de fábrica.

## Vía concreta siguiente

1. Completar fuentes primarias/fechas por sujeto.
2. Crear JSON de semillas con todos los campos exigidos por `entrada_schema_v1.json` y la gate Z90; ejecutar entry-only.
3. Cotejo/sello independiente C01–C20 sin exponer desenlaces al preparador.
4. Promover la entrada validada de forma auditable al path consumido por el workflow (o adaptar un workflow específico para consumir salida entry-only, previa revisión del contrato).
5. Habilitar acción GitHub con permiso `actions:write` para POST workflow_dispatch; alternativamente, usar el trigger push ya existente solo con un JSON final validado.
6. Descargar el artefacto y verificar RESULT, RECIBO, CEB y hashes.

La vía runner existe y es aislada de fábrica/destinos. Los bloqueos concretos son entradas ausentes/no preparadas, desajuste de ruta y ausencia de dispatch en la integración actual.