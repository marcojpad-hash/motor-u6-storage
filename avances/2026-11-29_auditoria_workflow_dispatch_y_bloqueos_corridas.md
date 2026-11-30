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

---

## Corrección de roster y estado documental — 2026-11-29 (supersede las tablas históricas anteriores)

La auditoría de las 19:40 CST se conserva como recibo histórico de la inspección del workflow, pero su roster de candidatos quedó obsoleto por correcciones verificadas después.

### F007 vigente: ocho originales, sin sustituto
1. Vincent van Gogh — Z90 provisional 1886-11-03.
2. Paul Gauguin — Z90 provisional 1897-11-08/09; resolver fechas discrepantes.
3. Marie Curie — Z90 provisional 1927-11-03; **permanece en F007**. El CSV vigente muestra F001_04 = Walt Disney; la duplicidad alegada queda retirada.
4. Franklin D. Roosevelt — Z90 provisional 1938-12-16.
5. Charlie Chaplin — Z90 provisional 1969-02-10; resolver discrepancia de nacimiento.
6. Henry Ford — Z90 provisional 1938-11-23.
7. Vladimir Lenin — Z90 provisional 1918-09-05.
8. Pablo Picasso — Z90 provisional 1964-02-14.

Émile Zola no sustituye a Curie ni integra F007. John F. Kennedy tampoco. Ambos quedan fuera del roster F007; Zola podría investigarse como candidato separado, sin reserva ni admisión en este estado.

### Mis 15 candidatos vigentes
Se conservan los diez no solapados de la reserva original:
- George Orwell — Z90 provisional 1945-05-25.
- Virginia Woolf — 1935-04-27.
- James Joyce — 1935-02-21.
- Beatrix Potter — 1936-03-26.
- Thomas Hardy — 1919-04-08.
- Alfred Nobel — 1890-08-17.
- Pyotr Ilyich Tchaikovsky — 1888-06-30.
- Frédéric Chopin — 1845-10-29 (revisar fecha de nacimiento y asiento parisino).
- Ada Lovelace — 1849-03-17.
- Charles Babbage — 1863-10-25 provisional (nacimiento en disputa).

Se retiran de mi reserva Jane Austen, Frida Kahlo, Diego Rivera, Mary Shelley y Alexander Graham Bell por solapamiento previo con el segundo agente. No se trabajarán como parte de mis 15.

Cinco reemplazos publicados en issue #465:
- Florence Nightingale — Z90 provisional 1901-08-03. Dossier: `avances/2026-11-29_dossier_nuevo_FLORENCE_NIGHTINGALE.md`, commit `9b0ae7825fc19584c3a3bdb9cceccc645982381b`. Acta/registro de nacimiento individual TNA RG 5/83/4058 localizado; el GRO publica como ejemplo el asiento individual de defunción de Florence (St George Hanover Square, entrada 35), pero falta inspección íntegra y captura de referencia.
- Robert Louis Stevenson — Z90 provisional 1890-07-07. Dossier: `avances/2026-11-29_dossier_nuevo_ROBERT_LOUIS_STEVENSON.md`, commit `7791adfb0e0faf5e0286ae949935782da52b6085`. Defunción localizada en Foreign Register 1894/161/FN/23; nacimiento individual aún no localizado.
- Emily Dickinson — Z90 provisional 1880-10-28. Dossier: `avances/2026-11-29_dossier_nuevo_EMILY_DICKINSON.md`, commit `64aa3fa6442696f4cf1e8b81db4abeb2152dacf8`. Archivo identifica registro de nacimiento del Dr. Cutter y existencia de certificado de defunción; faltan imágenes/folios individuales.
- Johannes Brahms — Z90 provisional 1890-11-11. Dossier: `avances/2026-11-29_dossier_nuevo_JOHANNES_BRAHMS.md`, commit `89018b19f243fb2794716d561b134cd097f3b2a1`. Referencia indirecta al asiento bautismal 494 de St. Michaelis; falta inspección del original y acta individual de defunción vienesa.
- Harriet Beecher Stowe — Z90 provisional 1887-12-29. Dossier: `avances/2026-11-29_dossier_nuevo_HARRIET_BEECHER_STOWE.md`, commit `aeacd3d3eba84147006e2c2d97fe47e31356009f`. Fechas/lugares apoyados por NPS, pero faltan las actas individuales de Litchfield y Hartford.

### Estado real de entrada y evidencia
Ninguno de los cinco reemplazos está LISTO_ENTRADA. En los cinco dossiers se registran explícitamente las piezas individuales faltantes y no se inventan cortes P/A/C. Tampoco están listos los otros diez ni los ocho originales F007: los expedientes previos siguen siendo investigación preliminar, sin JSON final ni recibo entry-only. No se han generado cortes P/A/C completos por sujeto. No se ha abierto custodia ni se ha hecho cotejo C01–C20.

La reserva de los 15 queda **provisional** hasta el cotejo de unicidad nominal por el custodio frente a C01–C20. Esta actualización no cambia la vía de ejecución: Marco decidirá entre el workflow exploratorio y PR #41. No se dispara ningún workflow en esta etapa.


## Corrección de reemplazo — Florence Nightingale retirada; Victor Hugo incorporado

Pecas/custodia verificó que Florence Nightingale aparece cuatro veces en el material sellado C01–C20 y que, además, el segundo agente ya la había retirado por incumplimiento documental del primer corte. **Florence queda FUERA** de mis 15; no se intentará reingresarla. Los otros cuatro reemplazos —Robert Louis Stevenson, Emily Dickinson, Johannes Brahms y Harriet Beecher Stowe— permanecen porque pasaron el cotejo de Pecas.

### Quinto reemplazo: Victor Hugo
- Dossier: `avances/2026-11-29_dossier_nuevo_VICTOR_HUGO.md`
- Commit: `32b3baf2579710f244f572d4ad7e57df7bf6824a`
- Nacimiento: 1802-02-26; referencia de acta individual Archives municipales de Besançon, Mémoire Vive, **1E184**.
- Defunción: 1885-05-22; Archives de Paris publica imagen del acta. Localizador de trabajo: **Paris 16e, acte 546, V4E 7322, vue 14**; fecha de redacción del acta 23-may-1885, evento declarado la víspera.
- Z90 provisional: **1877-01-23** (30,401 días de vida; floor(0.9 × 30,401) = 27,360 días).
- El CSV público vigente `casos/fabrica/calibracion_acumulada.csv` no devuelve coincidencia para “Victor Hugo” ni “Victor-Marie Hugo”. Tampoco coincide con F007, los diez nombres que conservo ni la lista publicada por el segundo agente. Unicidad frente a C01–C20 queda pendiente de confirmación custodial.
- Estado: PARCIAL; falta inspección directa de ambas imágenes y construir evidencia primaria fechada y P/A/C para todos los cortes. No es LISTO_ENTRADA.

### Lista de 15 vigente tras este cambio
George Orwell; Virginia Woolf; James Joyce; Beatrix Potter; Thomas Hardy; Alfred Nobel; Pyotr Ilyich Tchaikovsky; Frédéric Chopin; Ada Lovelace; Charles Babbage; Robert Louis Stevenson; Emily Dickinson; Johannes Brahms; Harriet Beecher Stowe; **Victor Hugo**.

Florence Nightingale queda expresamente excluida. No se ha abierto custodia ni desenlaces. No se han creado entradas ni recibos entry-only.


## Segunda corrección del quinto reemplazo — Victor Hugo retirado; Benjamin Franklin propuesto

La propuesta de Victor Hugo se retira antes de admisión. Su acta de nacimiento se levantó el 27-feb-1802 y registra que nació el 26-feb. La gate biográfica exige primer corte con cierre exactamente en nacimiento y fuente primaria fechada no posterior al corte; por tanto, esa acta no satisface el requisito documental de la primera ventana. No se reinterpretará la fecha del documento como fecha del evento.

### Benjamin Franklin — reemplazo provisional vigente
- Dossier: `avances/2026-11-29_dossier_nuevo_BENJAMIN_FRANKLIN.md`
- Commit: `fca2b30c1f67c0817bd46b1665df9976cf710bbd`
- Nacimiento: 6-ene-1706 Old Style = 17-ene-1706 Gregorian. El registro de bautismo de Old South Church contiene la entrada individual de Benjamin, hijo de Josiah y Abiah, fechada 6-ene-1706 Old Style. La colección RG0028 está identificada por Congregational Library & Archives; falta inspeccionar imagen/microfilm y confirmar la fecha material de la anotación. Esta pieza, si se confirma, cae en la misma fecha del primer corte al convertir calendario.
- Defunción: 17-abr-1790. No se ha localizado acta civil individual. Se identificó el registro de entierro de Christ Church (call number 2.1.0.11, v38) y el relato del médico John Jones, fechado 20-abr y publicado en *Gazette of the United States* el 24-abr-1790; son piezas primarias de entierro/testimonio contemporáneo, no acta civil.
- Z90 provisional: **1781-11-12** (30,771 días; floor(0.9 × 30,771) = 27,693 días).
- El CSV público vigente no devuelve coincidencia nominal para Benjamin Franklin. Tampoco aparece en F007 ni en las listas públicas de los dos agentes. La unicidad C01–C20 sigue pendiente del cotejo custodial.
- Estado: PARCIAL; no LISTO_ENTRADA. Falta imagen del bautismo, línea individual del entierro, recuperar el ejemplar original del periódico y construir evidencia primaria por cada corte con P/A/C justificadas.

El dossier de Victor Hugo se conserva como investigación retirada, con el motivo de exclusión añadido: `avances/2026-11-29_dossier_nuevo_VICTOR_HUGO.md`, commit de retiro `90d00675bf8474839b86cbb3e2ef331135ffd65f`.

### Lista vigente de mis 15 tras retirar Florence y Victor Hugo
George Orwell; Virginia Woolf; James Joyce; Beatrix Potter; Thomas Hardy; Alfred Nobel; Pyotr Ilyich Tchaikovsky; Frédéric Chopin; Ada Lovelace; Charles Babbage; Robert Louis Stevenson; Emily Dickinson; Johannes Brahms; Harriet Beecher Stowe; **Benjamin Franklin**.


### Aclaración crítica de fecha documental — Benjamin Franklin
El facsímil de la entrada Old South Church se localizó en Paul Leicester Ford, *The Many-Sided Franklin* (1899), p. 131. La imagen reproducida muestra “Jan. 6” y “Benjamin, of Josiah & Abiah Franklin”, y su crédito indica que procede de los registros de Old South Church. **1899 es la fecha de la reproducción, no la fecha del registro original.** El original subyacente se atribuye al registro de bautismos de 1705/06 Old Style; el microfilm RG0028 aún no se ha inspeccionado directamente.

Por eso, aunque la pieza primaria original podría coincidir con el nacimiento (6-ene-1705/06 OS = 17-ene-1706 Gregorian), la admisión al primer corte queda **PENDIENTE**: no se usará la fecha de publicación del facsímil como si fuera 1706 ni se asumirá sin revisar el contrato que `source_date` pueda tomar la fecha del documento original cuando el URL consultado es una reproducción de 1899. El dossier se actualizó con esta distinción y no se declara listo.


### Avance documental — Robert Louis Stevenson
Se localizó una fuente primaria individual de nacimiento que no figuraba en la primera pasada: Harry Ransom Center, **MS-4035, container 2.3**, “Baby record for Robert Louis Stevenson”, manuscrito de Margaret Isabella Balfour Stevenson, dos facsímiles de 30 hojas cada uno, rango 1850–1858. El catálogo describe el registro; la publicación de 1922, p. 9, transcribe fecha, hora, lugar, nombre, enfermera y médico. **No se da por cubierto el primer corte** hasta inspeccionar la hoja original/facsímil y comprobar que la anotación fue hecha el 13-nov-1850, no solo que describe el nacimiento de ese día. El bautismo se indica el 13-dic-1850 y no sustituye esa comprobación.
- Dossier actualizado: `avances/2026-11-29_dossier_nuevo_ROBERT_LOUIS_STEVENSON.md`
- Commit: `adf2e8c721d6dfd7c0067cd11190e31895362f97`
- Estado: PARCIAL; primer corte PENDIENTE; no JSON ni entry-only.


### Avance documental — Emily Dickinson
- **Nacimiento:** Jones Library identifica el “Birth record” de 1830 como fotocopia del registro de cumpleaños asentado por el Dr. Isaac Cutter y confirma que conserva el volumen médico original encuadernado. Una reseña contemporánea de la exposición de 1993 también describe el libro de cuentas de Cutter como registro de nacimiento. Falta inspeccionar el folio y fijar la fecha material de anotación; no se da por cubierto el primer corte solo por el año del expediente.
- **Defunción:** el Emily Dickinson Museum confirma la existencia del certificado individual y la causa asentada (“Bright's disease”), pero no publica imagen ni signatura. Se identificó la ruta oficial: Amherst Town Clerk y Massachusetts Archives 1841–1910; el índice estatal permite obtener volumen/página para luego recuperar la imagen. La cita individual aún no está localizada.
- **Control primario adicional:** obituario manuscrito de Susan Huntington Dickinson, publicado 18-may-1886, con anotación manuscrita “Died May 15, 1886. age 55”. Es evidencia contemporánea posterior al fallecimiento, no acta civil ni evidencia para un corte anterior.
- Dossier actualizado: `avances/2026-11-29_dossier_nuevo_EMILY_DICKINSON.md`, commit `142d4e99ee387fcaa045595082efceed96aba946`.
- Estado: PARCIAL; primer corte PENDIENTE de inspección del registro de Cutter; certificado de defunción pendiente de localización exacta; sin P/A/C completos ni entrada.

### Aclaración de reserva y fecha para los nuevos reemplazos
Los cuatro reemplazos que Pecas declaró limpios (Stevenson, Dickinson, Brahms y Stowe) permanecen reservados en la lista, pero “pasó el cotejo de duplicidad” no equivale a “apto para primer corte” ni a “LISTO_ENTRADA”. Cada uno conserva su propia revisión documental. Benjamin Franklin es el quinto reemplazo provisional; source_date del facsímil de 1899 vs fecha del registro original sigue pendiente de resolución, y no está admitido.


### Avance documental — Harriet Beecher Stowe
- **Nacimiento:** se identificó la serie de registros originales de Litchfield: *Births, Marriages, Deaths, 1727–1909*, Connecticut State Library call no. **1960**, microfilm **1516502**; además, el Barbour vol. 23 (1719–1854) puede proporcionar la cita town/volume/page para llegar al asiento. El índice no sustituye al original. Aún no se localizó la línea individual de Harriet Elizabeth Beecher ni se sabe la fecha material de anotación.
- **Defunción:** se identificó la colección original **Hartford Town and City Clerk Archives: Vital Records**, ID **MS-TownCityClerk-Vital**, registros c. 1680–1903, ahora en Hartford History Center, Hartford Public Library. Falta obtener volumen/folio exactos e imagen de la entrada de 1-jul-1896.
- **Primer corte:** PENDIENTE. No se ha demostrado que la entrada natal se registrara el propio 14-jun-1811; no se usará la fecha de evento como fecha documental por inferencia.
- Dossier actualizado: `avances/2026-11-29_dossier_nuevo_HARRIET_BEECHER_STOWE.md`, commit `b2370940818e28252ca6ee9effdab21363c1266b`.
- Z90 provisional se mantiene 1887-12-29 (31,064 días; 27,957 días al 90% entero). PARCIAL; sin P/A/C completos ni entrada.


### Avance documental — Johannes Brahms
- **Nacimiento:** identificado el camino archivístico oficial: Staatsarchiv Hamburg, Bestand **332-2 Generalregister**, índices alfabéticos de nacimientos 1816–1866; el índice da año, congregación y número del asiento. La referencia indirecta conocida apunta a St. Michaelis, registro 1833, asiento **494**, nacimiento 7-may-1833 3:30 y bautismo 26-may. Falta consultar el Generalregister y el libro parroquial.
- **Primer corte:** aún sin evidencia documental válida confirmada. El padre publicó un anuncio de nacimiento en *Wöchentlichen Nachrichten* el **8-may-1833**, un día después del nacimiento; el bautismo fue el 26-may. No se asignará source_date de 7-may al anuncio del 8.
- **Defunción:** se identificaron dos documentos primarios contemporáneos: *Totenzettel* de Wienbibliothek (Brahms, fallecimiento 3-abr-1897) y aviso de la Gesellschaft der Musikfreunde, Viena, 4-abr-1897, que declara fallecimiento el día anterior a las 9:00 y funeral el 6-abr. Falta asiento eclesiástico individual.
- Dossier actualizado: `avances/2026-11-29_dossier_nuevo_JOHANNES_BRAHMS.md`, commit `7f6e82ec423f4dff3e6e4b56a2913878524145e5`.
- Estado: PARCIAL; primer corte sin cubrir; sin P/A/C completos ni entrada.
