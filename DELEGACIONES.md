# Delegaciones Motor U7

Tablero vivo del callback del motor. Quien delega escribe aquí. Quien recibe lee aquí.

Este tablero es del Motor U7 (repo `motor-u6-storage`, rama de trabajo `alterno/cameo-pesos`; `U6` permanece en el slug del repositorio y en rutas/formatos históricos). El motor es un proyecto aparte y no lleva delegaciones en el tablero de CAPCOT (`capcot-capsulas-imaginantes/ajustes_entre_modelos/DELEGACIONES.md`), que lo dice así expresamente. Las órdenes por el bus viven como issues "[BUS] indicacion - <modelo>" en `agente-cero-costo`; este tablero es el espejo legible en el repo del motor.

Reglas: protocolo de ejecución y lectura en `PROTOCOLO_EJECUCION_Y_LECTURA_LLM.md`; arranque en `INICIO_SESION_CHATGPT.md`; custodia independiente; gate Z90 vigente; no tocar Engine V5 ni patterns 244; no calibrar con n=1; PRs sin fusionar sin Marco.

## Pendientes

### 1. Orden permanente — corridas diarias del Motor U7 por ChatGPT
- DE: Pecas (por orden de Marco, dueño, 2026-11-16)
- PARA: ChatGPT (cuenta marco.jp@live.com.mx)
- QUÉ: ejecutar ejercicios/corridas del Motor U7, meta ~30 corridas/día de casos NUEVOS e independientes asignados por el protocolo (lotes nuevos F007+), con reporte por corrida en el repo; preparar la verificación de la cohorte C01–C20 sin abrir la custodia (la abre Pecas); además búsqueda/investigación/programación cuando se pida por la misma vía. Sin cambiar pesos, sin tocar Engine V5 ni el catálogo de 244, sin declarar calibración, con custodia independiente y gate Z90 vigente. Retoma las órdenes abiertas de la reasignación Grok→ChatGPT del 2026-11-12: #36, #37, #38, #47, #48, #49, #50, #63, #64.
- ORDEN: issue "[BUS] indicacion - ChatGPT" en `agente-cero-costo`, #465 — https://github.com/marcojpad-hash/agente-cero-costo/issues/465
- PARA CUÁNDO: permanente, desde 2026-11-16; acuse diario al cierre del día
- ESTADO: PENDIENTE
- NOTA: C01–C20 ya están corridos (lote_20, 2026-11-08); no re-correrlos para inflar n. Fecha blanda: créditos ChatGPT caducan ~2026-11-24 (sin verificar). Límite honesto: el cuello de botella es la preparación de casos nuevos con fuentes y custodia, no la ejecución (~14–23 s por corrida).

## En progreso

(nada)

## Hechas

(nada)


## Seguimiento ChatGPT — 2026-11-20

La orden permanente del issue agente-cero-costo #465 sigue **PENDIENTE** en su objetivo principal de corridas nuevas e independientes. No se declara corrida nueva ni se incrementa n.

- Se preparó la tabla de predicciones congeladas C01–C20 en `casos/ciegos/lote_20/PREPARACION_UNBLINDING_CHATGPT.md` (commit `2668a0b9fd8419cbc6c8c3b9a0199dae61afd6a3`; lectura de vuelta blob `4366c717fd340112eadd52a343152fa3ae0dbc55`). Contiene 20/20 slots, H1/H2, escenario y destino personal predicho desde `SALIDA_CONGELADA.json`. **No se leyó `custodia/`, no se consultaron desenlaces y no se calculó HIT/MISS.** El unblinding sigue reservado a Pecas/custodio independiente.
- Revisión de F007: `semillas_lote_F007.py` contiene ocho sujetos con dos cortes por sujeto y referencias secundarias de Wikipedia; `destinos_lote_F007.py` lo identifica como ensayo metodológico del mismo actor. No acredita independencia de custodia ni un lote F007 preparado; la cola de fábrica visible contiene solo F001–F005. No se ejecutó ni se contó como casos independientes.
- Siguiente operación válida: preparar sujetos nuevos con fuentes primarias y cortes Z verificables; enviar el material de destino a custodio independiente; solo después ejecutar runner real y guardar RESULT/RECIBO/CEB/manifiesto. No reejecutar C01–C20.


## Seguimiento de órdenes reasignadas — 20-nov-2026, run operador

La orden permanente #465 continúa **PENDIENTE** en su objetivo principal: no se declaró ninguna corrida F007+ ni se incrementó n.

### Issue #64 — guardián Z90 en correr_estandar

- **Implementación propuesta en PR:** [PR #8](https://github.com/marcojpad-hash/motor-u6-storage/pull/8), rama `fix/issue-64-guardian-z90-correr-estandar`, head `5eda368d85851a42f6f82f069c56c93983c60da2`, destino `alterno/cameo-pesos`.
- **Evidencia:** check `runner-contract` SUCCESS, run [#43399816075](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/43399816075); ocho pruebas específicas declaradas en `motor/tests/test_guardian_z90_correr_estandar.py`.
- **Estado real al 2026-11-21:** PR abierto, sin merge; GitHub marca `mergeable=false` (`mergeable_state=dirty`), head `5eda368d85851a42f6f82f069c56c93983c60da2`, base `be98ec8645364b1330104de996fbd6339033547c` anterior al HEAD activo. El PR contiene `_guardian_z90` en `correr_estandar.py`; esta rama activa aún no lo invoca. La gate base ya calcula Z90 y valida ventanas/fechas. Clasificación: **GATE_Z90_IMPLEMENTADA_Y_PROBADA; RUNNER_CABLEADO_EN_PR_ABIERTO_CONFLICTIVO; NO_EJECUTABLE_ESTÁNDAR**.

### Issue #49 — cortes variables y Z90

- El protocolo normativo ya existe en `motor/PROTOCOLO_BIOGRAFICO_Z90.md`.
- Se corrigieron en esta rama `casos/fabrica/README.md`, `casos/fabrica/PROMPT_SEMILLAS_Z.md`, `motor/CONTRATO_ENTRADA_LLM.txt`, `INSTRUCCIONES_CONTINUIDAD_CHATGPT.md` y el docstring de `motor/calibracion/gate_z90.py`.
- Se eliminó la regla documental de tres cortes fijos; se explicitó Z90, ventanas acumulativas desde nacimiento, primer corte en nacimiento, último en Z90, número variable y separación preparador/custodio.
- **Brecha pendiente actual:** la gate implementa cálculo y validación temporal/evidencial; falta integrar y validar el guardián en el runner estándar (PR #8) y resolver la separación de funciones/custodia. No se ejecutó el motor.

Commits documentales: `c9df16250741348a1ce4bdee0814164b97d98ead`, `c27ae38f2a4b003d3ff95b0a306c579de6778cba`, `45e4abd88882a96c36439990f8ef3b80ee93681a`, `5f52acbda3553be89b01d12ee99ad86116cffb30`, `4d2ea0a06437262b9e127f6bbbe4acb1892d9484`.

### Otras órdenes #36, #37, #38, #47, #48, #50 y #63

Siguen abiertas en el bus adicional `agente-cero-costo`. Se consultaron en solo lectura. No se modificó ese repositorio ni se atribuyó avance no verificado. Sus trabajos de supervisor, Cancerbero, consulta dirigida/vecinos, sidecar histórico, inputs humanos y consulta LLM obligatoria siguen fuera de la evidencia de cierre de este run.



## Seguimiento ChatGPT — 2026-11-20, run operador 8

La orden permanente #465 sigue **PENDIENTE** en su objetivo de casos nuevos e independientes. No se ejecutó el motor, no se preparó entrada F007 y no se incrementó n. El issue #465 se mantuvo en solo lectura; el acuse diario está fijado para el cierre del día.

### Ejecuciones y registro de Actions

- Run [#44739754266](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/44739754266): el job `auditar` (job id `136300124552`) y todos sus pasos terminaron `completed/success`. Es una auditoría de Actions, **no una corrida del motor**.
- `avances/auditoria_corridas/ULTIMO_ESTADO.json` en main (blob `922087c6eab71716312434bae65b8e940b18781b`) conserva 87 registros y su más reciente es #44666733628 (2026-11-20 03:17:39Z); no incluye #44739754266. El snapshot está atrasado respecto del run observado. No se interpreta como ausencia de ejecución ni se modificó main.
- PR #8 sigue `OPEN / NOT MERGED`, `mergeable=false`, `mergeable_state=dirty`; el check `runner-contract` SUCCESS corresponde al head del 13-nov y no valida el HEAD activo ni la nueva gate por sí solo. El runner estándar de esta rama no tiene el guardián.

### Revalidación F007 y separación de funciones

- Semillas F007 (blob `850297da7a15af430ee4a7065e8579bd021b0174`): 8 sujetos, 8 cortes C1 y 8 cortes C2 (dos por sujeto); aparecen 8 referencias a Wikipedia. No constituye cohorte primaria e independiente.
- `casos/fabrica/fabrica.py` (blob `f956f4b3daa4498f790d7efe2d6623646f3589aa`), `preparar_z`: importa `SEMILLAS_Z` y `DESTINOS` en el mismo proceso; después escribe `entrada.json`, `desenlace_sellado.json` y, si el destino lo contiene, `destino_sellado.json`. No es ruta entry-only. `correr` abre los desenlaces después del compromiso. No invocar ninguno de esos comandos para F007.
- `motor/calibracion/gate_z90.py` (blob `9638f4c705c12593d38de749c68f0813cbeb405e`, revisión `Z90_BIRTH_DEATH_WINDOWS_V1_20261121`): calcula Z90 desde nacimiento/muerte; valida `z_trabajo=z90_date=Z90`, `window_start` desde nacimiento, cierres crecientes, último cierre = Z90 y evidencia no posterior a cada corte. No prueba custodia humana ni integración del runner.
- Sin ruta entry-only, runner válido, fuentes primarias y custodia independiente no se prepara ni ejecuta una cohorte. C01–C20 y sus custodias permanecen intactos.

### Riesgo de autoridad en workflows de main (solo lectura)

Los tres workflows de main inspeccionados conservan `permissions: contents: write` y operaciones que hacen push a main, pese a que el contrato de esta rama declara main `SOLO_CONSULTA`:

- `.github/workflows/fabrica-lote-diario.yml` (blob `bdcec6c6c95de6f7f49e70e78d2875c382772fe0`): `workflow_dispatch`, ejecuta `preparar-z` + `correr` y puede hacer push a main.
- `.github/workflows/fabrica-real-traza.yml` (blob `f142b7b59baf306bc8d8bda0c2a6e00fae0a0566`): `push`/dispatch sobre main; ejecuta `--rehacer CAL_F005_01_COURBET` y puede subir manifiestos a main. Ese input repetido no es un caso F007+ independiente.
- `.github/workflows/auditar-corridas-actions.yml` (blob `8e85e31ba938dd62e63787433bece6c1ea8b5c36`): cron/workflow_run, `contents: write`, commit y push de snapshots a main; run #44739754266 observado.

No se disparó ni modificó ningún workflow; no se tocaron permisos, secretos, ramas, main, motores, patrones, candados ni evidencia congelada. La incompatibilidad de autoridad queda documentada para resolución autorizada.

## Seguimiento operador único — 2026-11-21, run 11

### Gate biográfico Z90

- **EJECUTADO:** commit `fa1a73bed69d22ed4667c6ad3322f2f16542df70` en `alterno/cameo-pesos`. Actualiza `motor/calibracion/gate_z90.py`, contrato/prompt y agrega `motor/tests/test_gate_z90_biografico.py`.
- **CAMBIO:** cálculo determinista Z90 desde fechas exactas de nacimiento/muerte con truncamiento `(días * 9) // 10`; igualdad obligatoria de `z_trabajo` y `z90_date`; `window_start` igual al nacimiento en cada corte; cierres exactos, crecientes y último cierre = Z90; `claim_date` y fecha de fuente primaria no posteriores al cierre individual.
- **PRUEBA LOCAL:** 14 pruebas aisladas pasaron sobre una copia de trabajo. **CI VERIFICADO:** run [#44965447828](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/44965447828), job `runner-contract`, 53 pruebas pasaron en 0.42 s.
- **MANIFIESTOS:** el generador `motor/scripts/regenerar_manifestos_trabajo.py` ejecutó correctamente en CI y produjo 367 entradas de unificación, 368 compactas y 369 líneas SHA. Hashes impresos: gate `af15e325d0477237e3a4fb3fad892b3561b69d603f41ffdab765aaa6e602d782`; contrato `12704aa096b0066362fd440aff461044289428881df4a88ddcd909e5275bad1c`; test `6d84a5a4eb2fd89b5c99f1b12e78d3220c7e30a588b5a1c14b09683e995411c4`. Se añadió un artefacto CI de 1 día para recuperar los manifiestos completos y actualizar el repositorio; todavía no se declara la regeneración remota verificada.
- **LÍMITE:** la gate comprueba campos y fechas; no demuestra independencia humana del custodio ni acumulación semántica de vectores. La integración en `correr_estandar` continúa en PR #8, OPEN/NOT MERGED.
- **F007 revalidado:** 8 sujetos, 2 cortes por sujeto, fuentes secundarias Wikipedia, sin fecha de nacimiento/muerte ni ventana explícita desde nacimiento. No es cohorte independiente y debe fallar la nueva compuerta. No se ejecutó ni se contó ninguna corrida.

### Auditoría de autoridad de rama — workflow de Actions en main

- **EVIDENCIA:** run `44961081920`, job `137019808201`, 2026-11-21 17:17 CDMX aprox. Ejecutó `python scripts/auditar_corridas_actions.py` y publicó el commit `bac12846b184f2a7b4e0e2f3f6c7e45a` en `motor-u6-storage/main`.
- El workflow de main declara `permissions: contents: write`, hace checkout de `main` y ejecuta `git push origin HEAD:main`. Contradice la autoridad `main = SOLO_CONSULTA`.
- El snapshot de esa ejecución informa 67 corridas y 1 fallo, pero `avances/auditoria_corridas/ULTIMO_ESTADO.md` conserva como última corrida la `44930761392`: el job consulta solo runs `completed`, por lo que se excluye a sí mismo mientras está `in_progress`. El registro queda desfasado inmediatamente después de cada autoauditoría.
- **NO TOCADO:** no se revirtió el commit, no se cambió el workflow de main, no se cambiaron permisos y no se ejecutó el motor. La corrección de ese workflow requiere autorización expresa para modificar main o deshabilitarlo.


## Verificación posterior a la reconciliación documental — 2026-11-21

- Se corrigieron las afirmaciones obsoletas sobre Z90 en `INSTRUCCIONES_CONTINUIDAD_CHATGPT.md` y `motor/CONTRATO_ENTRADA_LLM.txt`: la gate de fábrica ya implementa el cálculo y la validación temporal; el cableado en `motor/correr_estandar.py` sigue pendiente en PR #8 (OPEN/NOT MERGED).
- Registro de cambios: `avances/2026-11-21_ChatGPT_aclaracion_gate_z90.md`, commit `cd84673d06cc9b810aa7c95e1673462ed3af64c2`.
- CI posterior a las dos correcciones documentales: run [#44967844378](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/44967844378), commit probado `16db5d6701dd1484b6003557a4c248d1ffc58916`, **53 passed in 0.33s**, 0 skipped, 0 failed. Manifiestos regenerados en modo read-only: 367 archivos de unificación, 368 compactos y 369 líneas SHA256. Artifact `motor-u6-manifests-44967844378`, digest `sha256:d17fdf379501f4c637bb20aeb147ce1512cf15cb26d5be4d1125fbc210351241`, vence `2026-11-23T00:41:37Z`.
- Esta prueba acredita contratos y manifiestos, no una corrida del motor ni independencia de F007. No se ejecutó el motor, no se abrió custodia, no se incrementó n y no se modificó `main`.

 
## Actualización de ejecución — 2026-11-22 — Issue #64 / Z90

- **EJECUTADO en la rama autorizada alterno/cameo-pesos:** motor/correr_estandar.py ahora llama a _guardian_z90(case) después de normalizar/filtros y antes de construir/ejecutar el motor. Si la gate rechaza, el runner escribe RESULT y _RECIBO_EJECUCION.json con BLOQUEADO_GUARDIAN_Z90 y sale con código 8. El veredicto se incorpora también al resultado y al recibo de corridas admitidas.
- **EJECUTADO:** se normalizó la salida de efectividad_corte_retenido para que previo_error y visto_error existan en éxito y fallo, sin None.
- **PRUEBAS:** se añadió motor/tests/test_guardian_z90_correr_estandar.py con siete pruebas. El fixture histórico ahora contiene fecha de nacimiento, fecha de muerte, Z90 calculada, ventanas acumulativas desde nacimiento y último corte exactamente en Z90; el fixture anterior del PR no contenía nacimiento/muerte y no era válido para probar PASS.
- **CI cableado:** .github/workflows/test-motor-contracts.yml incluye el test nuevo y se ejecuta en pushes a alterno/cameo-pesos. Run [#45002771468](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/45002771468): **60 passed in 0.86s**, job runner-contract SUCCESS. El run previo #45002766038 probó la integración sin el test nuevo (53 passed); el run #45002771468 es la evidencia que sí incluye las siete pruebas nuevas.
- Commits: runner bb6a31d9a77d43ac106f77927f9347b8bbadee7d; pruebas 1d878000c791eb108b4175c8471c5b3b3114caf6; workflow 658f3f27a61f70e16d95de916d23e3af93b5aae2. Lecturas de vuelta confirmadas.
- **Estado de alcance:** PR #8 sigue OPEN / NOT MERGED / mergeable=false; no se fusionó ni se modificó su rama. El runner activo ya tiene el cableado y CI verde, pero esto no crea cohorte independiente, no acredita custodia y no autoriza F007. No se ejecutó el motor con casos reales, no se incrementó n y no se tocaron Engine V5, patterns 244, candados, main ni custodias.


## Auditoría de workflows con escritura a main — 2026-11-22

Lectura de los ocho workflows presentes en alterno/cameo-pesos. **No se disparó ningún workflow y no se modificó main.** Riesgos confirmados en el contenido:

- .github/workflows/auditar-corridas-actions.yml: schedule cada hora y workflow_run; permissions contents:write; checkout explícito de main; hace git push origin HEAD:main cuando cambia el snapshot.
- .github/workflows/fabrica-lote-diario.yml: workflow_dispatch; contents:write; por defecto ejecuta preparar-z (carga semillas y destinos juntos) y luego correr; hace push directo a main. Está expresamente fuera de uso bajo el contrato vigente.
- .github/workflows/fabrica-real-traza.yml: workflow_dispatch y push en main; contents:write; regenera manifiestos y los empuja a main; además ejecuta un caso F006 sellado y puede modificar resultados.
- .github/workflows/update-mortality-wpp.yml: workflow_dispatch y push en main; contents:write; puede descargar y escribir datos WPP en main.
- .github/workflows/chatgpt-startup-contract.yml y traza-campo-244.yml también se activan por push a main, pero la lectura de sus triggers no muestra escritura automática a main en el fragmento revisado.
- .github/workflows/test-motor-contracts.yml ejecuta pruebas en main y alterno/cameo-pesos; es el CI de validación, no un workflow de producción.

**Decisión operativa:** mantenerlos sin ejecutar. La rama activa no debe usar fabrica-lote-diario, fabrica-real-traza, auditar-corridas-actions ni update-mortality-wpp como atajos. La corrección estructural requiere cambiar la política de escritura de esos workflows en main, pero main está en modo solo lectura y no se alterará desde esta operación. La integración Z90 y sus pruebas sí permanecen en la rama activa, con CI de contratos ya verificado en run #45002771468.

## Seguimiento operador único — 2026-11-23 — ruta entry-only e índice de casos previos

- **EJECUTADO:** se endureció casos/fabrica/preparar_entrada_solo.py para indexar case_id y sujetos visibles antes de escribir. Lee solo resultados.jsonl, entradas JSON previas, entradas staged y casos/ciegos/**/entrada.json excluyendo cualquier ruta custodia. F007 se indexa mediante AST literal; no se importa ni ejecuta semillas_lote_F007.py.
- **PROTECCIÓN:** los directorios C01–C20 reservan sus IDs sin abrir SALIDA_CONGELADA ni custodia. Un índice previo ilegible o malformado bloquea la escritura. La unicidad de sujetos contra identidades selladas C01–C20 sigue siendo responsabilidad del custodio, que debe comprobarla con su índice privado antes de sellar.
- **PRUEBAS VERIFICADAS:** el primer fixture AST falló por un salto de línea escapado; se corrigió sin tocar lógica de producción. CI run #45172870551, commit 9f99f15de4bef42544157865ff8881c0f41f225e: runner-contract SUCCESS, 78 passed in 1.09s. Run previo #45172749593 quedó como fallo de fixture y no se cuenta como verificación.
- **F007 revalidado:** ocho sujetos, dos cortes por sujeto, referencias secundarias Wikipedia y ausencia de fechas exactas de nacimiento/muerte/Z90; la gate actual lo rechaza. No se abrió destinos_lote_F007.py ni ninguna custodia.
- **ESTADO DE PREPARACIÓN:** no hay JSON de semillas nuevo en semillas_entrada ni entradas staged en entradas_solo; no se creó destino, desenlace, RESULT, RECIBO o CEB; n no aumentó. No se ejecutó el motor.
- **BLOQUEO PUNTUAL:** falta una cohorte con fuentes primarias y entrega/sello del custodio independiente. La ruta entry-only ya existe y CI la prueba; no sustituye la custodia. PR #8 continúa OPEN/NOT MERGED; main permanece SOLO_CONSULTA.
- **PRIVACIDAD:** no se añadieron sujetos, semillas, destinos ni datos operativos personales al repositorio. La discrepancia de visibilidad pública frente a la política documentada sigue sin resolver; no se cambiaron permisos ni secretos.

## Seguimiento operador único — 2026-11-24, 00:28 CDMX

- **Rama y CI:** HEAD observado de `alterno/cameo-pesos` = `315c9369a9ec941d450213b7f049a9f2174d1831`; su commit más reciente añade solo este registro documental y su padre verificado es `82a0b0dac5074d8f00955abdfa291c8752e050fb`. El último CI de contratos es run [#45173282278](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/45173282278), sobre el código `5fe3b6d6d4740597141dc8b508a513632e64ca05`: **78 passed**. No atribuir ese CI a una corrida del motor.

- **Preparación entry-only verificada:** `casos/fabrica/preparar_entrada_solo.py` (blob `891e37a482207399f9f929824e0935486b4b95b1`) acepta JSON, exige `case_id` y sujeto nuevos, `freeze=z_trabajo=z90_date`, versión exacta de `gate_z`, `z_work_kind=CASE_CUTOFF` y `z_work_date` igual al último corte. Escribe únicamente `entrada.json` y `entrada.sha256`; no crea destinos, desenlaces, RESULT ni RECIBO. `semillas_entrada/` contiene solo README y esquema; `entradas_solo/` no existe en el árbol actual: no hay entradas staged.

- **Gate Z90 verificada:** `motor/calibracion/gate_z90.py` (blob `5d4627514e7aa33500183fc395b6795bb4fb925d`) declara revisión `Z90_BIRTH_DEATH_WINDOWS_V2_20261123`; calcula Z90 desde nacimiento/muerte, exige igualdad exacta de `z_trabajo` y `z90_date`, primer inicio en nacimiento, cierres crecientes y último cierre exactamente en Z90. La gate no demuestra por sí sola independencia humana del custodio ni acumulación semántica de la evidencia. El runner estándar conserva `NO_CONFIGURADO` no bloqueante para casos genéricos sin disciplina declarada; la ruta entry-only fuerza `gate_z` y los campos temporales para los casos nuevos.

- **F007 revalidado sin abrir destinos ni custodia:** `semillas_lote_F007.py` (blob `850297da7a15af430ee4a7065e8579bd021b0174`) mantiene ocho sujetos y dos cortes por sujeto, referencias secundarias Wikipedia y ausencia de fechas de nacimiento/muerte/Z90 completas. No cumple la cohorte independiente. No se abrió `destinos_lote_F007.py`, ninguna carpeta `custodia/` ni desenlaces. No se reejecutó C01–C20.

- **Muestra y ejecución:** `CALIBRACION_ACUMULADA.md` registra 45 casos sellados/evaluados y 5 `NO_SELLADO`; F006/Courbet es reevaluación y no incrementa n. Semillas nuevas: 0; entradas staged: 0; corridas F007+: 0; incremento de n: 0; RESULT/RECIBO/CEB/manifiestos nuevos: 0. Consumo de créditos de este corte: 0; saldo restante: no observable en esta conexión.

- **Autoridad de rama:** la última auditoría automática visible en U6 `main` es run [#45300660200](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/45300660200), SUCCESS, que escribió el commit `8532017650362e0333259c375bad9361b7185701` en `main`. La escritura sigue contradiciendo `main=SOLO_CONSULTA`. No se revirtió ni se modificó el workflow, permisos, secretos o main.

- **Decisión de ejecución:** no hay cohorte con fuentes primarias, Z90 completo y sello de custodio independiente. La siguiente acción válida es recibir esa cohorte separada; entonces el preparador solo podrá escribir entradas mediante `preparar_entrada_solo.py`, y el runner requerirá RESULT/RECIBO/CEB/manifiesto y lectura de vuelta por caso. No declarar calibración ni aumentar n antes de esas evidencias.

### Corrección de CI entry-only — 2026-11-24

- **EJECUTADO:** se corrigió `.github/workflows/test-motor-contracts.yml`. La ruta `casos/fabrica/test_preparar_entrada_solo.py` había quedado fuera del comando pytest por una continuación YAML ambigua; ahora está incluida explícitamente en un bloque `run: |` con las demás suites.
- **Commit:** `03527aca1556761162a10680b78c3ac61e0f5635`; blob del workflow releído: `184472b46d66e4d442faa30dca26def35b3072bc`.
- **CI VERIFICADO:** run [#45341793466](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/45341793466), job `runner-contract` SUCCESS, **78 passed in 1.69s**. El log confirma que pytest recibió `casos/fabrica/test_preparar_entrada_solo.py`; la regeneración de manifiestos y su artifact también terminaron SUCCESS.
- La corrección valida el contrato de preparación y el runner; **no** ejecuta casos reales, no crea destinos ni demuestra custodia independiente. n permanece en 45 sellados/evaluados; 5 siguen `NO_SELLADO`; incremento de n = 0.


## 2026-11-24 22:00 CDMX — reconciliación operativa y correcciones

- Rama activa `alterno/cameo-pesos`: HEAD `2d32677b`. `main` permanece solo consulta en HEAD `5b0331f`; ese commit de main fue generado por el workflow automático de snapshot de Actions, no por esta ejecución. No se revirtió ni se escribió en main.
- **Corrección de estado técnico:** la gate Z90 está completa en la rama activa: calcula Z90 desde nacimiento/muerte, exige primer corte en nacimiento, ventanas acumulativas y último corte exactamente en Z90. `motor/correr_estandar.py` invoca el guardián. `preparar_entrada_solo.py` escribe únicamente `entrada.json` y `entrada.sha256`; no importa destinos. No ejecutar `fabrica.py preparar-z` ni `fabrica.py correr`.
- Último CI de la rama activa observado: 78 pruebas aprobadas en run 45341793466, sobre commit anterior al HEAD documental actual. No se lanzó CI manualmente en este corte.
- **F007 sigue inválido:** 8 sujetos, 2 cortes por sujeto, fuentes secundarias Wikipedia y sin campos/validación Z90 conforme al schema. No se crearon entradas ni se ejecutó el motor.
- El custodio no respondió después del comentario #465 `7146005810`. No existe cohorte sellada ni acuse independiente. No se accedió a custodia.
- **Corrección de n:** `CALIBRACION_ACUMULADA.md` reportaba 45 filas evaluadas, pero cinco filas F001_D022 reutilizan exactamente los cinco hashes de entrada de F001. Según la regla anti-duplicados, la muestra independiente es **n=40**. Recuento corregido: H1 8/40 (20.0%), H2 5/40 (12.5%), set 12/40 (30.0%), escenario 10/40 (25.0%), destino exacto 12/35 (34.3%) y polaridad 23/35 (65.7%). Se añadió reconciliación sin alterar filas históricas. F006/Courbet, filas de integración y reevaluaciones no aumentan n.
- `resultados.jsonl` tiene 62 filas y 53 case_id distintos; no se usa ese total como n experimental.
- PR #38 sigue abierto y sin merge. Su HEAD `3a6cbf6887a79fcb7c5b0c12891e1bed322a7975` tiene un CI exitoso de 82 pruebas (run 45461576292). Las pruebas comprueban el bloque de contexto y referencias estables, pero no comparan explícitamente H1/H2/top-1 antes y después; esa invariancia sigue sin prueba directa.
- `avances/2026-11-24_ChatGPT_tercera_capa_lectura_contextual.md` es una propuesta documental; no equivale a implementación. No confundirla con la rama separada de PR #38.
- Se creó `avances/2026-11-24_fuentes_primarias_candidatos_z90.md` con fuentes oficiales y cálculos provisionales para dos candidatos. La búsqueda del ledger público no encontró coincidencia exacta, pero la unicidad final depende del índice privado del custodio.
- No se modificaron motores canónicos, pesos, catálogo 244, FREEZE, salidas congeladas, secretos ni permisos. No se abrió ni cerró PR. No hubo corridas nuevas.
- **Siguiente compuerta mínima:** acuse del custodio confirmando unicidad y entregando el sellado independiente. Entonces preparar solo entradas entry-only y ejecutar con el runner real, leyendo de vuelta RESULT, RECIBO, CEB y manifiesto.


### Trazabilidad del registro 22:00
- HEAD observado al iniciar el corte: `2d32677b`.
- Commits de documentación creados en este corte: `aa8f605f` (reconciliación de muestra), `4ff0dbb7` (dossier de fuentes/Z90) y `a186358c` (este tablero).
- Estos commits actualizan solo documentación; no contienen nuevas entradas de caso ni cambios al motor.


### Corrección de candidatos — 2026-11-24, posterior al acuse
- El comentario de Marco `7146005810` es la autoridad vigente: los dos sustitutos son **Elizabeth II y Michelangelo Buonarroti**. La versión anterior del dossier que incluía Edward VII fue un error de lectura y queda supersedida por `avances/2026-11-24_fuentes_primarias_candidatos_z90.md`.
- Elizabeth II: duración recalculada con la gate: 35,204 días; 31,683 días al 90%; Z90 2013-01-17. Coincide con el cálculo del comentario del propietario.
- Michelangelo: 32,491 días; 29,241 días al 90%; Z90 1555-04-06. El cálculo coincide con el comentario del propietario.
- Michelangelo permanece **PENDIENTE_SOURCE_DATE**: la edición de 1875 declara que la copia de las `Ricordanze` es de época de Michelangelo, pero el custodio debe validar la fecha material/procedencia de esa copia para el primer corte. No preparar entrada hasta esa confirmación.
- Marie Curie queda excluida por duplicidad; Florence Nightingale queda excluida porque la copia/certificación de nacimiento disponible tiene fecha de registro posterior al nacimiento.
- No hay respuesta del custodio ni cohorte sellada. No se crean semillas ni se ejecuta el motor.


### Trazabilidad de corrección de candidatos
- Dossier actualizado para reflejar exactamente la pareja propuesta por el propietario en #465: Elizabeth II + Michelangelo. Se eliminaron los datos de Edward VII.
- El cálculo de Elizabeth II quedó corregido a 35,204 días / 31,683 días al 90% / Z90 2013-01-17. El cálculo de Michelangelo queda 32,491 / 29,241 / Z90 1555-04-06.
- La entrada de las `Ricordanze` permanece `PENDIENTE_SOURCE_DATE`; no se prepara hasta validación del custodio.
- Commit de corrección del dossier: se registra en el historial del archivo; este tablero no contiene nuevas semillas ni predicciones.


### Nota posterior — snapshot automático de main, 2026-11-24 22:14 CDMX
- U6 `main` avanzó de `5b0331f` a `c87bf6f549309601a981eac1e128b42f1f75510c` por el workflow `Auditoría de corridas Motor U6`, run [45545245246](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/45545245246), SUCCESS.
- El commit fue de `github-actions[bot]` y solo modificó `avances/auditoria_corridas/ULTIMO_ESTADO.json` y `ULTIMO_ESTADO.md`; no alteró motores ni patrones. Es una escritura automática en `main`, en tensión con `SOLO_CONSULTA`; esta ejecución no la produjo ni la revirtió.
- El snapshot no incluye el run que lo generó: el documento sigue mostrando como última auditoría la 45488723151 de las 15:12 CDMX. No tratar el snapshot como evidencia de una corrida predictiva ni como inventario completo de Actions.
- HEAD de trabajo después de los registros documentales: `f57830ed9b246a3e9f9682da80788364f0f46756`.


### 2026-11-27 — LECTURA_FUNCIONAL_AGNOSTICA_V1

- Contrato y skill agnósticos añadidos en docs; plantilla de contrato, esquema JSON, CLI post-corrida y suite sintética en motor.
- La etapa prepara un paquete mínimo por rutas declaradas y valida una revisión de otro modelo ligada a hashes. El sidecar puede ALLOWED o BLOCKED antes del handoff; no altera RESULT, RECIBO, H1/H2, ranking, pesos ni motores canónicos.
- CI: run 46106989385, success, 134 passed en 50.30 s.
- Límite explícito: la identidad del revisor es DECLARED_ONLY; no hay autenticación criptográfica ni llamada automática a otro modelo. No se declara integración automática en correr_estandar.py ni reparación de C-F8.


### 2026-11-27 — CEB opcional no bloqueante y CI

- **Hallazgo:** FlowVerifier convertía cualquier STAGE_ERROR en bloqueo aunque el reporte del componente declarara OPTIONAL_STAGE_FAILED con required=false. El error opcional quedaba como CEB INCOMPLETE, aunque no impedía el flujo obligatorio.
- **Corrección en rama activa:** los fallos con required=false ahora quedan como FAILED_OPTIONAL_STAGE y anomalía explícita OPTIONAL_STAGE_FAILED; el CEB resultante es VERIFIED_FLOW_WITH_ANOMALIES. Si required=true o el campo no existe, el fallo sigue produciendo INCOMPLETE. No se oculta el error.
- **Regresión:** se añadieron dos pruebas: opcional falla sin bloquear y fallo requerido sigue bloqueando.
- **CI VERIFICADO:** run 46109112168, job runner-contract SUCCESS, 138 passed in 84.46 s. El workflow ahora incluye el runtime y el test CEB en sus filtros y en pytest. El primer ajuste del workflow produjo un run sin jobs por YAML inválido; se corrigió y el run posterior quedó SUCCESS.
- **Manifiestos:** regeneración ejecutada por CI y artifact 15248309793 descargado/revisado; SHA-256 nuevo del runtime CEB: 25935b543556ccf4f309a92b9fdea6111b7c85e4850d74b377998bad33e81e7a. El snapshot ULTIMO_ESTADO.json/MD de la rama no refleja estos runs recientes (último registro visible: 10-nov); para este corte la fuente de verdad fue Actions + logs + artifact, no ese snapshot.
- No se ejecutaron casos nuevos, no se incrementó muestra, no se abrió custodia/destinos y no se modificaron motores canónicos, catálogo 244, pesos, FREEZE ni main.

- Commits verificados: runtime 0bebbd74; tests df1846d; workflow corregido d022b943 (el commit previo 02a4e5b produjo un run sin jobs y no se cuenta como validación). Bitácora 318f7a6e; tablero 078e883.
## Estado operativo U7 — 2026-11-29

- Autoridad de rama: `docs/CONTRATOS_OPERATIVOS_V7.md` en `alterno/cameo-pesos`. `CONTRATO_OPERATIVO_RAMA_VIGENTE.md` es el puntero archivado. `motor/CANDADO_OPERATIVO_V7.json` se conserva sin cambios como snapshot de `alterno/version-unificada-7`; no es el contrato ni el verificador runtime vigente.
- Salida primaria H verificada: `hipotesis_trayectoria_abierta.hipotesis`, cardinalidad variable, alimentada por `rank_fusion` con soporte vectorial multiescala e inercia geométrica. H1/H2 son aliases históricos, no hipótesis exclusivas. `apuesta_multiescenario` se forma después del set y no es probabilidad.
- `confianza_apuesta_u7` es observador posterior B1–B6, separado del predictor. `lectura_funcional_v1` sigue siendo revisión funcional posterior y exige evaluador independiente.
- Lote 29-nov: ocho case_id exploratorios únicos, 4–7 H abiertas por caso; una repetición corregida no aumenta n. No son F007 independientes. F007 independiente permanece en 0 porque no hay cohorte de desenlaces sellados entregada por custodio.
- Se corrigió el empaquetado del workflow U7 para preservar y verificar `CEB_LEDGER_MANIFIESTO`, ledger, recibo, entrada y RESULT por SHA-256. Se amplió la prueba end-to-end para verificar vectorización/inercia, set abierto, apuesta multiescenario y artefacto.
- CI ampliado para ejecutar las pruebas del constructor abierto, observador, alineación vectorial y cableado end-to-end. `46305702268` detectó una aserción obsoleta de rank H2; se corrigió para no congelar valores dinámicos. `46305954238` terminó SUCCESS: 157 pruebas aprobadas en 65.47 s.
- Los ocho artefactos históricos del lote no contienen el manifiesto CEB separado; no se retrodeclaran completos. El nuevo workflow lo exige para futuras corridas.
- Commits de esta actualización: `b60d515` (manifiesto CEB), `852c3ce` (prueba end-to-end), `755f8db` (contrato U7), `f5d229f` (registro de corridas), `3ce66ee` (CI).
- Revalidación F007: 8 sujetos, dos cortes cada uno, fuentes Wikipedia secundarias; no cumple fuente primaria/Z90 completo. `semillas_entrada/` solo contiene README/esquema y no hay `entradas_solo` ni cola F007. La ruta entry-only es segura para preparar solo entrada, pero no se generaron semillas porque falta un custodio independiente real.
- No se ejecutaron `fabrica.py preparar-z`, `fabrica.py correr`, `fabrica-lote-diario.yml` ni `fabrica-real-traza.yml`; no se abrió destinos/custodia ni se reejecutaron casos congelados.
- Commits posteriores: `89ef1a1` (corrección de aserción dinámica H1/H2), `9a8e833` (CI y revalidación F007). La lógica de validación del manifiesto CEB pasó una prueba sintética con recibo/ledger histórico; los artefactos históricos siguen sin el manifiesto separado.

## Seguimiento ChatGPT — 2026-12-06 — bloqueo de disparo entry-only

- **INSPECCIONADO:** `casos/fabrica/preparar_entrada_solo.py` (blob `891e37a482207399f9f929824e0935486b4b95b1`) valida entradas y escribe únicamente `entradas_solo/<case_id>/entrada.json` + `entrada.sha256`; no crea destinos ni resultados.
- **INSPECCIONADO:** `.github/workflows/ejecutar-biografico-z90-entry-only.yml` (blob `e545f93cceb36ecf3943cff4a1926863f61ead65`) solo tiene trigger `push` y filtra cambios en `casos/fabrica/entradas_solo/*/entrada.json`; no declara `workflow_dispatch`.
- **INSPECCIONADO:** `.gitignore` (blob `84326e73a22808d50a32e967608f41bba0cf4fe7`) excluye `casos/fabrica/entradas_solo/` completa. Por tanto, la salida normal del preparador no entra en un commit mediante `git add` ordinario y no activa el workflow. La vía de forzar archivos ignorados o subirlos directamente por API no se usa: expondría una entrada operativa en el repositorio y el contrato actual no documenta esa excepción.
- **VERIFICADO:** existe la ruta entry-only y su workflow; no se verificó una ruta segura y autorizada para transportar la entrada al runner. No se ejecutó workflow ni se creó una entrada artificial.
- **BLOQUEO TÉCNICO CONCRETO:** desacuerdo entre el destino local ignorado y el trigger remoto por push. Resolver mediante un mecanismo explícito de transferencia que preserve privacidad y separación preparador/custodio (por ejemplo, un canal de artifact/dispatch con validación de hash y acceso restringido), o una decisión documentada del propietario sobre versionar entradas públicas. No cambiar ahora `.gitignore`, workflow, permisos ni visibilidad.
- **CONTINUIDAD:** la cohorte sigue sin poder ejecutarse hasta que exista entrada completa y custodia independiente. La ruta entry-only no debe contarse como corrida ni como incremento de n.


## Seguimiento ChatGPT — 2026-12-07, verificación de rama U7

- **Contrato vigente:** `docs/CONTRATOS_OPERATIVOS_V7.md` (consolidación 2026-11-26, base dbb60e7). El archivo raíz `CONTRATO_OPERATIVO_RAMA_VIGENTE.md` está archivado y redirige a ese contrato; no usarlo como autoridad.
- **Z90:** corregir el diagnóstico histórico de que el runner estándar no invoca la gate. En esta rama, `motor/correr_estandar.py::_guardian_z90` carga `calibracion/gate_z90.py`, llama `validar_entrada(case)` y se invoca antes de ejecutar el motor (bloque próximo a línea 849 del archivo leído). La gate calcula Z90 desde nacimiento/muerte y valida ventanas/cortes; `motor/tests/test_gate_z90_biografico.py` contiene pruebas de aceptación/rechazo. **Esto es inspección de código y pruebas declaradas; no se ejecutó pytest en este run.** El bloqueo antiguo de integración de PR #8 queda obsoleto para esta rama; no afirmar suite ejecutada.
- **F007:** relectura de `semillas_lote_F007.py`: ocho sujetos, dos cortes cada uno y referencias marcadas como secundarias/Wikipedia. No es cohorte primaria independiente apta; no ejecutar ni incrementar n.
- **Separación preparador/custodio:** `casos/fabrica/fabrica.py::preparar_z(semillas, destinos)` importa ambos módulos en el mismo proceso y escribe `entrada.json` y `desenlace_sellado.json` (y `destino_sellado.json` cuando aplica). No es una ruta entry-only. `correr` abre desenlaces. Se mantiene prohibido invocar `preparar-z`/ `correr` para esta preparación sin ruta entry-only real y custodio independiente.
- **Resultado de este run:** 0 corridas nuevas; n no incrementado; no se abrió custodia ni destinos, no se modificaron canónicos, pesos, catálogo 244, candados, FREEZE ni main.


## Revalidación del operador — 2026-12-09

### Estado técnico observado en `alterno/cameo-pesos`

- **Z90:** la implementación vigente ya calcula Z90 desde nacimiento/muerte y valida `z_trabajo`, `z90_date`, primer corte en nacimiento, ventanas acumulativas, cierres crecientes y último corte exactamente en Z90. Blob actual de `motor/calibracion/gate_z90.py`: `5d4627514e7aa33500183fc395b6795bb4fb925d`, revisión `Z90_BIRTH_DEATH_WINDOWS_V2_20261123`.
- **Runner:** `motor/correr_estandar.py` contiene `_guardian_z90` y llama `validar_entrada(case)` antes de ejecutar el motor. Blob: `7fc1e031b4fe1c4da07e7c7b2f607cfc36deafe7`. El bloqueo documental antiguo que afirmaba que el runner estándar no invocaba la gate queda superado en esta rama.
- **Pruebas:** `motor/tests/test_gate_z90_biografico.py` contiene 16 pruebas de aceptación/rechazo (blob `7d8360185598776723d6b60ef0543bf8fafe216a`). En este run solo se inspeccionaron código y pruebas; no se ejecutó pytest ni se atribuye un resultado de CI nuevo.
- **PR #8:** sigue OPEN, NOT MERGED y `mergeable=false` (head `5eda368d85851a42f6f82f069c56c93983c60da2`). No se requiere integrarlo para describir el cableado que ya está presente en la rama activa; no se modifica ni se fusiona.
- **F007:** `semillas_lote_F007.py` continúa con ocho sujetos, dos cortes por sujeto y referencias secundarias/Wikipedia; no aporta la cohorte primaria independiente ni la evidencia de custodia requerida. No ejecutar ni contar como F007 independiente.
- **Ruta entry-only:** existe `casos/fabrica/preparar_entrada_solo.py`, que produce únicamente entrada y SHA; también existe `.github/workflows/ejecutar-biografico-z90-entry-only.yml`, pero el workflow solo escucha `push` en `casos/fabrica/entradas_solo/*/entrada.json`. El `.gitignore` excluye `casos/fabrica/entradas_solo/`. La ruta de preparación y la ruta de transporte/activación siguen desacopladas; no se fuerza el versionado ni se envía una entrada por API.
- **Actions exploratorias:** runs `46821708052` y `46821931594` terminaron SUCCESS para el mismo `EXPLORATORIO_ANDREW_NG_20261202`; la segunda fue corrección/repetición. Son evidencia de ejecución exploratoria, no de cohorte ciega certificada y no incrementan n independiente. No se localizó un run posterior en `alterno/cameo-pesos`.
- **Bus #465:** último comentario visible del 2026-12-03. No se emitió acuse en este run ni se declararon corridas nuevas.

### Clasificación de este run

- **INSPECCIONADO:** contrato U7 vigente, tablero, Issue #465, gate, runner, pruebas, preparador entry-only, workflow, `.gitignore`, PR #8 y Actions de la rama activa.
- **VERIFICADO:** cableado Z90 en el runner activo; existencia de 16 pruebas declaradas; incompatibilidad concreta entre salida ignorada y trigger push; F007 no apto; dos runs exploratorios del mismo case_id.
- **NO EJECUTADO:** pytest, preparación de semillas, runner predictivo, workflows, custodia y corridas independientes.
- **PENDIENTE ÚNICO PARA REABRIR F007:** cohorte de sujetos nuevos con fuentes primarias y fechas/cortes completos, entrada transportable por canal autorizado y custodia independiente sellada. No abrir destinos ni custodia desde el preparador.


## Seguimiento ChatGPT — 2026-12-10 · revalidación U7

### Autoridad y compuerta Z90

- Se leyó la autoridad vigente `docs/CONTRATOS_OPERATIVOS_V7.md` (blob `fa76649282dbbe02747eb9b3c88d7ee60d5961b4`, consolidada 2026-11-26). Sustituye los contratos históricos anteriores.
- `motor/calibracion/gate_z90.py` (blob `5d4627514e7aa33500183fc395b6795bb4fb925d`) ya implementa cálculo de Z90 desde nacimiento/muerte y las reglas R8: primer corte exactamente en nacimiento, `window_start` de cada corte igual al nacimiento, cierres estrictamente crecientes y último corte exactamente en Z90. También valida evidencia y fechas de corte.
- `motor/motor/MOTOR_V15_3_UNICO_20260927.py` (blob `e80e14bf709bddb3ce2d93b68508f43c077dcc1b`) contiene `_aplicar_gate_z90` y la invoca en `run()` inmediatamente después de `_validate_case`. La gate corre cuando el caso declara `gate_z` o `z_trabajo+modo_z`; si no lo declara, el contrato conserva el comportamiento anterior.
- **Corrección de continuidad:** la nota del 20-nov que describía la gate como incompleta y el cableado como pendiente quedó superada por el contrato/código V7 posteriores. El gate está implementado y cableado condicionalmente. No ejecuté la suite en este run; las pruebas nombradas en el contrato son evidencia documental, no una ejecución mía.

### Ruta entry-only y F007

- Existe `casos/fabrica/preparar_entrada_solo.py` (blob `891e37a482207399f9f929824e0935486b4b95b1`). Acepta un JSON en `semillas_entrada/` y su salida prevista es solo `entradas_solo/<case_id>/entrada.json` + `entrada.sha256`; carga helpers puros, no carga destinos, no ejecuta el motor ni crea desenlaces. Incluye validación de duplicados visibles y advierte que el custodio debe comprobar identidades selladas C01–C20 en su índice privado.
- **No ejecuté** esa ruta: no hay aún una semilla nueva, primaria y validada lista para entrada, ni se verificó una custodia independiente para aceptar el lote.
- F007 sigue inválido como cohorte independiente: `semillas_lote_F007.py` (blob `850297da7a15af430ee4a7065e8579bd021b0174`) contiene 8 sujetos con 2 cortes por sujeto, referencias Wikipedia secundarias y etiquetas de preparador/custodio bajo el mismo actor GrokPrincipal. No abrir destinos/custodia; no ejecutar F007 ni contarlo.

### Muestra y corridas

- `casos/fabrica/CALIBRACION_ACUMULADA.md` (blob `5c78d221924c06f984a60b60a8da7a66a4276eea`) reconcilia **n=40 independientes**, no 45 filas históricas: cinco F001_D022 repiten los mismos input_sha256 de F001. No permite calcular top-1/top-3 del ranking completo.
- `casos/resultados/resultados.jsonl` (blob `deaf430df9d89b3b2b507c6eafada98a736226b9`) contiene 62 registros JSON válidos; fechas entre 2026-10-24 y 2026-11-14. Registros F007 encontrados en ese JSONL: 0. Ninguna corrida nueva se declara en este seguimiento.
- **Estado #465:** orden permanente sigue PENDIENTE para corridas nuevas independientes; no se incrementa n, no se calibran pesos y no se reejecutan C01–C20.


### Aclaración posterior — corrida exploratoria Andrew Ng (2026-12-02)

La lectura del bus #465 y la recuperación del artifact de Actions confirman que sí hubo **una ejecución exploratoria real**, distinta de una simulación:

- Run **46821931594**, job `ejecutar`: `completed / success`; head branch `alterno/cameo-pesos`, head SHA `23f5d11132092f5a6119b68e75ea72a66761c488`.
- Artifact **15575174088**, `motor-u7-46821931594-1`, SHA-256 del ZIP `7b2ab0b345f16cf3dd1016d006af3d8fe2e5ebf89c2e906f607816907f428745`. Inventario: `entrada.json`, RESULT, RECIBO, CEB ledger + manifiesto y hashes; no hay archivo de destino, desenlace ni custodia dentro del ZIP.
- `case_id=EXPLORATORIO_ANDREW_NG_20261202`, corte vivo `Z=2026-12-02`, 5 cortes y fuentes primarias fechadas. RECIBO `COMPLETED`; guardian Z90 `PASS`; resultado `gate_z90.status=OK`.
- Verificación local del artifact: SHA-256 de `entrada.json` coincide con `RECIBO.input_sha256` (`5328f212…029c886`); SHA-256 de RESULT coincide con `RECIBO.output_sha256` (`032971b9…109325a`); el CEB ledger coincide con el SHA del manifiesto (`555037e4…155c0e9b`), 16,200,133 bytes y 32,831 líneas.
- **Clasificación:** EJECUTADO y artefactos VERIFICADOS como corrida exploratoria. **NO_CERTIFICADA_COMO_CIEGA/INDEPENDIENTE**: el propio input la define como pública/no ciega, no contiene destino sellado ni custodio independiente. No es F007, no es calibración y no incrementa n=40.
- El run usó la versión declarada `V15.3_UNICO_WORKING_OPEN_HYPOTHESES_20261020_R1`; no se extrapola a una afirmación de rendimiento del motor actual ni a top-1/top-3.

Esta aclaración corrige cualquier lectura de la nota anterior que pudiera sugerir que no hubo ejecución U7 alguna: sí hubo una exploratoria verificable el 2-dic; siguen siendo **0 corridas F007+ certificadas e independientes** en la evidencia revisada.


### Transporte entry-only añadido — 2026-12-10

- Se añadió `.github/workflows/u7-entry-only.yml` en la rama autorizada; commit `799a99c09d90e539722a820c512858b6aa85bc5c`, blob leído de vuelta `d5976f48749e22bd5f27f8217e21801726e81496`.
- Disparador limitado a push en `alterno/cameo-pesos` cuando cambia `casos/fabrica/semillas_entrada/*.json`. Ejecuta solo `preparar_entrada_solo.py`; empaqueta las entradas de ese push (`entrada.json` + `entrada.sha256`) y un manifiesto `ENTRY_ONLY_STAGED_CUSTODIAN_PENDING` en un artifact de 30 días.
- Seguridad de la ruta: `permissions: contents: read`, checkout con `persist-credentials: false`; sin secretos, sin destinos, sin desenlaces, sin invocar `fabrica.py preparar-z` ni `fabrica.py correr`, sin ejecutar el motor y sin `git push`. La carpeta `entradas_solo/` sigue ignorada por Git; el artifact es el transporte sin versionar entradas.
- Validación estática: YAML parseado correctamente con PyYAML 6.0.3; lectura de vuelta del archivo verificada. Consulta de Actions para el commit del workflow: cero runs, como se esperaba porque el cambio no toca la ruta de semillas. **No se disparó ni se ejecutó el workflow.**
- El workflow existente `fabrica-lote-diario.yml` sigue sin usarse: su ruta `preparar-z` importa semillas y destinos en el mismo proceso, su ruta de corrida abre desenlaces y el cierre intenta `git push origin HEAD:main`. No cumple la autoridad de rama ni la separación de funciones.
- **Resultado:** se resolvió documental y técnicamente el transporte de una futura preparación entry-only; todavía no hay semilla nueva apta, aceptación de custodio ni ejecución certificada. La nueva ruta no habilita ni autoriza saltarse esas compuertas.


## Seguimiento ChatGPT — 2026-12-10, run 11

- Contrato vigente confirmado: `docs/CONTRATOS_OPERATIVOS_V7.md`; el archivo raíz homónimo está archivado y no gobierna.
- La ruta `preparar_entrada_solo.py` y su suite existen; el workflow `u7-entry-only.yml` solo transporta entradas nuevas/modificadas a un artifact. No se encontró run de ese workflow entre las diez Actions más recientes; no se disparó ni se ejecutó pytest.
- F007 revalidado desde `semillas_lote_F007.py`: ocho sujetos; las evidencias están tipadas como secundarias/Wikipedia y preparador/custodio se asignan a `GrokPrincipal`. No acredita independencia ni fuentes primarias. No se abrió destino ni custodia.
- Issue maestro #465: 39 comentarios; último acuse 2026-12-03, correspondiente al exploratorio Andrew Ng del 2-dic. El recibo/CEB/artefacto acreditan ejecución exploratoria, no corrida ciega certificada ni incremento de n; no hay entrega custodial independiente registrada después.
- Gate Z90 vigente en la rama activa calcula el corte desde nacimiento/muerte y valida ventanas y extremos; no se ejecutó su suite en este run.
- **Resultado:** cero casos nuevos preparados/ejecutados; n independiente sin incremento; C01–C20 intactos. No se abre #465 con acuse fuera del cierre diario ni se cambia ningún PR.
- **Siguiente paso mínimo:** fuente primaria individual admisible para un sujeto no repetido y confirmación de un custodio realmente independiente; luego preparar solo entrada mediante la ruta aislada y esperar destino sellado antes de cualquier corrida.


## Revalidación ChatGPT — 2026-12-10

La orden permanente #465 sigue **PENDIENTE** para corridas nuevas certificadas. No se preparó entrada, no se ejecutó runner y no se incrementó n.

### Gate Z90: estado real actualizado

- El contrato vigente es `docs/CONTRATOS_OPERATIVOS_V7.md`; la gate activa `motor/calibracion/gate_z90.py` (blob `5d4627514e7aa33500183fc395b6795bb4fb925d`) ya implementa R8: calcula Z90 desde nacimiento/muerte; exige fechas exactas; primer corte en nacimiento; `window_start` igual a nacimiento en cada corte; cierres estrictamente crecientes; último corte exactamente en Z90; `z_trabajo` y `z90_date` coincidentes. **La gate no está pendiente de implementar.**
- PR #8 sigue OPEN, NOT MERGED y `mergeable=false`; no se hizo merge. La gate completa está en la rama activa, pero el runner estándar no debe considerarse habilitado por el PR abierto ni por la mera existencia del código.

### F007: rechazo estructural confirmado sin abrir destinos

Se releyó únicamente `casos/fabrica/semillas_lote_F007.py` (blob `850297da7a15af430ee4a7065e8579bd021b0174`):

- Ocho sujetos; dos cortes por sujeto; las evidencias se declaran `tipo_fuente=secundaria` y usan Wikipedia.
- Los cortes usan fechas parciales (`1886`, `1888-02`, etc.), no fechas exactas `YYYY-MM-DD`.
- Las entradas no aportan `fecha_nacimiento`, `fecha_muerte`, `z90_date` ni `window_start`; el primer corte no es el nacimiento y el último no está fijado al Z90 calculado.
- La gate vigente las rechaza por R8 y por la falta de fuentes primarias aptas. Los nombres de preparador y custodio comparten el actor base `GrokPrincipal`; no hay recibo externo que pruebe dos actores/procesos independientes.
- No se abrió `destinos_lote_F007.py`, ninguna carpeta `custodia/`, ni desenlaces. F007 no se cuenta como cohorte independiente.

### Ruta entry-only: existe, no equivale a corrida

- `casos/fabrica/preparar_entrada_solo.py` existe (blob `891e37a482207399f9f929824e0935486b4b95b1`); escribe solo `entrada.json` y `entrada.sha256`, y no incluye destino.
- Su suite `test_preparar_entrada_solo.py` existe (blob `6faa007e40a41c4648262df81302907c6c57fde6`); incluye rechazo de fuentes secundarias y campos de destino, además de pruebas de duplicados y escritura segura.
- `.github/workflows/u7-entry-only.yml` existe (blob `d5976f48749e22bd5f27f8217e21801726e81496`); solo reacciona a JSON nuevos/modificados en `casos/fabrica/semillas_entrada/*.json`, genera un artefacto de entrada para custodia y declara explícitamente `engine_executed=false` y `custodian_acceptance_required=true`.
- **No se ejecutaron pytest ni el workflow en este run.** No se creó semilla ni se disparó el workflow. La ruta reduce el acoplamiento preparador/destino, pero no reemplaza la fuente primaria, el sujeto/case_id nuevo, la custodia independiente ni el runner validado.

### Siguiente paso mínimo

Sustituir F007 por sujetos nuevos con fuentes primarias fechadas, completar cada biografía conforme a R8 antes de formular H1/H2 y entregar las entradas a un custodio independiente para que selle destinos. Después de recibir el manifiesto/recibo de custodia y confirmar runner/CI, ejecutar casos nuevos uno por uno. Hasta entonces: **n sin incremento; cero corridas certificadas nuevas**.



### Reconsulta de ejecución y custodia — 2026-12-10, 14:03 CDMX

- Actions más reciente consultada: auditoría de corridas, run **48516987163**, iniciado 2026-12-10 09:40:35Z (03:40:35 CDMX), estado `completed/success`. Job `auditar` (149049533195) y todos sus pasos: `completed/success`. Es una auditoría del inventario de corridas; **no ejecutó el motor ni creó un caso**.
- Issue maestro **#465** continúa `open`; `updated_at=2026-12-03T02:05:06Z`. El último comentario visible sigue siendo el acuse del 2-dic sobre `EXPLORATORIO_ANDREW_NG_20261202`; no hay entrega posterior de destino sellado por custodio independiente.
- La ruta `u7-entry-only.yml` no se disparó ni aparece evidencia de una semilla nueva. No se ejecutó pytest, no se preparó entrada y no se invocó runner.
- Repositorio `motor-u6-storage`: visibilidad actual consultada por API = `private`; coincide con la clasificación privada de memoria compartida en esta reconsulta.
- **Resultado:** 0 casos nuevos certificados en esta reconsulta; n independiente no aumenta. F007 continúa rechazado por la evidencia ya documentada; C01–C20 permanecen fuera de alcance de reejecución.
- **Siguiente paso mínimo verificable:** recibir un sujeto/case_id realmente nuevo con fuentes primarias fechadas aptas y, por separado, un custodio independiente identificado que acepte sellar el destino. Después preparar únicamente la entrada con la ruta entry-only; no ejecutar hasta que el recibo de custodia y el runner estén verificados.


## Seguimiento ChatGPT — 2026-12-10, operador autónomo

- **Orden #465:** revisada en solo lectura; el acuse diario de este corte se emite por el canal autorizado. No se declara corrida nueva ni se incrementa n.
- **F007:** releída `casos/fabrica/semillas_lote_F007.py` (blob `850297da7a15af430ee4a7065e8579bd021b0174`): conserva ocho sujetos, dos cortes y referencias Wikipedia secundarias. No es cohorte apta para certificación independiente. No se abrió ni consultó ningún archivo de custodia o destinos.
- **Separación de funciones:** se verificó que existe `casos/fabrica/preparar_entrada_solo.py` (blob `891e37a482207399f9f929824e0935486b4b95b1`), ruta aislada cuyo contrato declara que solo escribe `entrada.json` y `entrada.sha256`; carga helpers puros y no carga destinos ni ejecuta el motor. No se invocó porque no hay cohorte nueva con fuentes primarias aptas y custodia independiente entregada.
- **Z90:** la gate vigente en esta rama contiene implementación R8 para biografía cerrada: calcula Z90 desde nacimiento/muerte, exige ventana desde nacimiento, primer corte en nacimiento, cierres crecientes y último corte exactamente en Z90. El runner estándar inspeccionado es `motor/correr_estandar.py`; esta lectura de código no se presenta como corrida ni como prueba de integración end-to-end.
- **Ejecución verificable más reciente en el bus:** el acuse del 2026-12-02 documenta `EXPLORATORIO_ANDREW_NG_20261202`, run Actions `46821931594`, con RESULT/RECIBO/CEB/manifiesto verificados; fue exploratorio, no F007 ciego, y no incrementa n independiente. No se atribuye una corrida posterior.
- **Conteo de este corte:** 0 casos independientes F007+ ejecutados; 0 incremento de n; 1 caso exploratorio histórico verificado (2-dic). C01–C20 no se reejecutaron.
- **Bloqueo concreto:** falta una cohorte nueva elegible con fuentes primarias fechadas para cada corte y un destino sellado entregado por custodio independiente. La ruta entry-only ya existe; no es el bloqueo actual.
- **Privacidad:** el listado actual de GitHub devuelve `motor-u6-storage` como privado; la discrepancia anotada el 2-dic como público no se reproduce en la visibilidad actual consultada el 10-dic. No se cambiaron permisos.
- **Límites preservados:** sin tocar Engine V5, catálogo 244, pesos, FREEZE, C01–C20, destinos ni custodia; sin merge ni ejecución simulada.


## Seguimiento ChatGPT — 2026-12-11, revalidación 10:04 CDMX

- Contrato vigente confirmado: `docs/CONTRATOS_OPERATIVOS_V7.md` (blob `fa76649282dbbe02747eb9b3c88d7ee60d5961b4`). El archivo histórico `CONTRATO_OPERATIVO_RAMA_VIGENTE.md` no es autoridad; el contrato vigente identifica U7 como nombre operativo.
- **Separación entry-only:** existe `casos/fabrica/preparar_entrada_solo.py` (blob `891e37a482207399f9f929824e0935486b4b95b1`). Su código escribe únicamente `entrada.json` y `entrada.sha256`; no importa destinos ni ejecuta el motor. La suite `test_preparar_entrada_solo.py` existe en esta rama. No se ejecutó pytest en este run; por tanto, no se declara suite aprobada en este corte.
- **Gate Z90:** el archivo de la rama activa contiene cálculo de Z90 desde nacimiento/muerte y validación R8 de primer corte en nacimiento, ventanas con inicio en nacimiento, cierres crecientes y último corte exactamente en Z90. Esto actualiza el diagnóstico antiguo de gate incompleta; no acredita por sí mismo corrida ciega ni custodia.
- **F007 / cohorte:** no se preparó ni ejecutó. La ruta entry-only no sustituye fuentes primarias aptas, revisión de duplicados por custodio, destino separado y sello independiente. No abrir destinos/custodia; no reejecutar C01–C20; n no aumenta.
- **Actions:** el run más reciente visible en `motor-u6-storage` es auditoría programada sobre `main` (#48706302640, SUCCESS, 2026-12-11 03:30:32Z); no es ejecución U7 ni prueba de entry-only. No se dispararon workflows.
- **Issue maestro #465:** consultado en solo lectura; continúa abierto. No se emitió acuse de cierre diario en este corte.

**Clasificación:** EJECUTADO = lecturas de contrato, tablero, código entry-only, gate y suite; VERIFICADO = blobs y contenido leídos desde la rama activa; NO EJECUTADO = pytest, preparación, corrida y workflows; PENDIENTE = cohorte nueva con fuentes primarias y custodio independiente que entregue destino sellado.

## Seguimiento ChatGPT — 2026-12-11, revalidación 20:01 CDMX

- Rama de trabajo verificada: `alterno/cameo-pesos`, HEAD `5b7912c2572c8fe80a68bfe27c60f51d68ed616a`. `main` se consultó solo para instrucciones y estado de Actions; no se escribió ni se cambió de rama.
- Issue maestro #465 consultado en solo lectura: continúa abierto. No se encontró entrega de cohorte ni recibo/manifiesto de destino sellado por custodio independiente.
- F007 releído: `casos/fabrica/semillas_lote_F007.py` mantiene ocho sujetos, dos cortes y evidencia marcada secundaria (Wikipedia); no es una cohorte válida para n independiente. No se abrió `destinos_lote_F007.py`, custodia ni desenlaces.
- Corrección de diagnóstico Z90: la gate de la rama activa ya implementa R8 para biografía cerrada (cálculo desde nacimiento/muerte, primer corte en nacimiento, ventanas desde nacimiento, cierres crecientes y último corte exactamente en Z90). La suite `motor/tests/test_gate_z90_biografico.py` contiene pruebas de esos rechazos. Código y pruebas fueron inspeccionados; **pytest no se ejecutó** en este run.
- Separación de funciones: existe `casos/fabrica/preparar_entrada_solo.py` y `casos/fabrica/test_preparar_entrada_solo.py`; la ruta escribe entrada y hash sin recibir destinos. Código y tests inspeccionados; **no se invocó** el preparador ni se ejecutó su suite, porque no hay cohorte nueva apta.
- PR #8 continúa OPEN/NOT MERGED; su existencia no se presenta como integración. La gate R8 observada en la rama operativa es una implementación separada y no se atribuye a ese PR.
- Última Action consultada en `main`: auditoría de corridas #48873775322, SUCCESS, 2026-12-11 14:55 CDMX. Es inventario/auditoría, no ejecución del motor, preparación entry-only ni prueba de U7.
- **Resultado de este corte:** 0 corridas nuevas independientes; n no aumenta. No se modificaron motor canónico, catálogo 244, pesos, candados, FREEZE, resultados ni ramas protegidas. No se dispararon workflows.
- **Siguiente paso mínimo:** sustituir F007 por sujetos/case_id nuevos con evidencia primaria fechada para cada corte; cerrar fechas vitales y secuencia Z90; entregar por separado el destino sellado y su manifiesto de custodia. Entonces ejecutar la ruta entry-only y verificarla antes de cualquier runner.
