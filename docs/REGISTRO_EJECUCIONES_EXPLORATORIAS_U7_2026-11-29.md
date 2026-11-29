# Registro de ejecuciones exploratorias U7 — 2026-11-29

## Alcance y criterio de conteo

Al cierre de esta sesión hay **10 sujetos/casos exploratorios ejecutados con éxito** en U7: dos ejecuciones previas del 26-nov y ocho casos nuevos preparados y ejecutados el 29-nov.

Se cuenta un caso por sujeto/case_id final, no por número de commits, archivos ZZZ/RETRY ni intentos de CI. Los dos casos heredados corresponden a Demis Hassabis y Fei-Fei Li. En ambos, el artefacto de la ejecución exitosa conserva el identificador ZZZ_RETRY; las variantes y reintentos adicionales no aumentan n.

Los ocho casos nuevos son exploratorios, no ciegos y no de calibración. Se construyeron con hitos profesionales públicos y fuentes primarias; los vectores P/A/C son codificación interpretativa, no hechos psicológicos objetivos. No se prepararon destinos ni desenlaces sellados.

**Límite de interpretación:** `confianza_apuesta_pct` es una salida estructural del observador U7, no una probabilidad calibrada ni una tasa de acierto. En los diez resultados `calibrada=false`.

## Resultados

| Sujeto | Case ID del artefacto | Run Actions | H1 | H2 | Confianza U7 | Recibo / CEB |
|---|---|---:|---|---|---:|---|
| Demis Hassabis | `ZZZ_z_RETRY_DEMIS_HASSABIS_20261126` | [45864696050](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/45864696050) | `schwartz_07_logro` | `12_obtencion` | 61.46% | RECIBO COMPLETED; artefacto antiguo sin CEB_LEDGER incluido |
| Fei-Fei Li | `ZZZ_z_RETRY_FEIFEI_LI_20261126` | [45864948542](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/45864948542) | `9_audaz_empresa` | `schwartz_07_logro` | 48.58% | RECIBO COMPLETED; artefacto antiguo sin CEB_LEDGER incluido |
| Tim Berners-Lee | `EXPLORATORIO_TIM_BERNERS_LEE_20261129` | [46283364587](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283364587) | `schwartz_10_autodireccion` | `bbk_03_individualista` | 83.12% | RECIBO COMPLETED + CEB_LEDGER |
| Vint Cerf | `EXPLORATORIO_VINT_CERF_20261129` | [46283476961](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283476961) | `20_sacrificio_por_un_ideal` | `schwartz_10_autodireccion` | 75.18% | RECIBO COMPLETED + CEB_LEDGER |
| Lisa Su | `EXPLORATORIO_LISA_SU_20261129` | [46284226983](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46284226983) | `arquetipo_el_gobernante` | `social_04_rogers_difusion_innovaciones` | 65.23% | RECIBO COMPLETED + CEB_LEDGER; versión corregida |
| Frances Arnold | `EXPLORATORIO_FRANCES_ARNOLD_20261129` | [46283666140](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283666140) | `20_sacrificio_por_un_ideal` | `berlin_01_erizo` | 66.43% | RECIBO COMPLETED + CEB_LEDGER |
| Geoffrey Hinton | `EXPLORATORIO_GEOFFREY_HINTON_20261129` | [46283739249](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283739249) | `schwartz_07_logro` | `berlin_01_erizo` | 61.31% | RECIBO COMPLETED + CEB_LEDGER |
| Yoshua Bengio | `EXPLORATORIO_YOSHUA_BENGIO_20261129` | [46283835092](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283835092) | `20_sacrificio_por_un_ideal` | `schwartz_10_autodireccion` | 62.61% | RECIBO COMPLETED + CEB_LEDGER |
| Jennifer Doudna | `EXPLORATORIO_JENNIFER_DOUDNA_20261129` | [46283932945](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283932945) | `20_sacrificio_por_un_ideal` | `berlin_01_erizo` | 62.11% | RECIBO COMPLETED + CEB_LEDGER |
| Katalin Karikó | `EXPLORATORIO_KATALIN_KARIKO_20261129` | [46284033069](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46284033069) | `20_sacrificio_por_un_ideal` | `schwartz_10_autodireccion` | 62.53% | RECIBO COMPLETED + CEB_LEDGER |

## Recibos y hashes de los ocho casos nuevos

Todos los recibos nuevos registran `status=COMPLETED`; todos los RESULT contienen `confianza_apuesta_u7.status=EJECUTADA` y `calibrada=false`. Cada artefacto nuevo incluye entrada, RESULT, recibo y ledger CEB.

| Case ID | Input SHA-256 | Output SHA-256 | Duración (s) |
|---|---|---|---:|
| Tim Berners-Lee | `6adf9115cfad192fb7a776e05b2fccd01da5f9e769e324bdaa9614bd828b7286` | `d4bb146e402cfbf8459e6213858cd664c26e2d0427caabe10e56673bd1dd1bbb` | 12.620 |
| Vint Cerf | `984e9a7dbcd92c4f8c1741a53cf73d9212fd1c6954afe400ce885609d3ed33d3` | `a3f93970df7703c4e22314e6ae4eb9434fcd33167b0bea38b845c4becc88c8e9` | 9.646 |
| Lisa Su (versión corregida) | `1bdd952540de7c928d67acaaaddfac3d576ff1ec9df7bc8895b5f2725e044698` | `83b555d00cd7e8b4d7c743ccf6a281c697e062cae031495aa893d59bc1b43982` | 6.896 |
| Frances Arnold | `49444927090bef60a9c1430d8b48dc39304bc4869dd1267a1efc2f07ec51f64d` | `4c0e7b363ffd55b395628ff8d3fb44932bff8f04be6db5f9c8ef8bdc949c45cf` | 6.523 |
| Geoffrey Hinton | `97aa3560eb0d4e8849f627c79176c44acf424d359d846186201e4bc64d4f915f` | `1567b4779068d35f132267d4503c6040f182e93f5a164497424f62830eef7061` | 10.923 |
| Yoshua Bengio | `f0017c1894aca93b6a25ef8e9383d17702b3c6e963135cce165f1299c4de719b` | `b994cb6487c15bab81f2e532360c17eb0d36497ae8dcf9eb860969522cd19440` | 10.041 |
| Jennifer Doudna | `8815c6a23dd214fe3c5366b77dffdf923b37a22e96daa96e33b026919d7a8ba2` | `7a89206145bd8f879549a423fe2f74f5e91eac427b8adf20c93ab40b0e05365c` | 8.892 |
| Katalin Karikó | `f564abd94458f7497b13095ff326061f90a71680897fd19fdbf6682ef69814c7` | `5ca63b7c476be96de1a11882c97502b30d3ecd4fde2d46bf80f1830d9652dfff` | 9.289 |

Hash de motor canónico observado en los ocho recibos nuevos: `665c39a2861e58772522e91272563260d980908b1d4ab9f7092d3413d0c36082`.
Hash de patrones observado en los ocho recibos nuevos: `d827dcc3882634ec2d21b3a480d0fee811b28d8fa1b73bab04f0af2c2d6667a1`.

## Reintentos y correcciones no contados como casos nuevos

- Tim Berners-Lee: los runs [46283266300](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283266300) y [46283320796](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46283320796) fallaron en la compuerta Z90 por precisión de fechas mensuales frente al cierre del corte. Se corrigieron los cierres y el run final válido es 46283364587. Los dos fallos no aumentan n.
- Lisa Su: el run 46283572945 ejecutó la primera versión. Se afinó `claim_date` de `2012-01-03` a `2012-01` para no inventar precisión diaria que la fuente no aporta. El run final de referencia es 46284226983. La corrección no aumenta n.
- Los reintentos ZZZ/RETRY de Demis y Fei-Fei no se cuentan por separado; solo se conserva una ejecución exitosa por sujeto.

## Estado y límites

- Casos exploratorios ejecutados: **10** (2 previos + 8 nuevos).
- Casos nuevos del 29-nov con paquete completo RESULT/RECIBO/CEB: **8**.
- Casos ciegos nuevos F007: **0**.
- Desenlaces sellados o custodia abierta: **ninguno**.
- Calibración de U7: **NO CALIBRADA**.
- No se calcularon HIT/MISS, top-1/top-3 ni tasa de acierto. Los resultados H1/H2 son salidas de clasificación del motor y la confianza U7 no es probabilidad.
