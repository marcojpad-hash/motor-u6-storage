# 2026-12-02 — ChatGPT

## Qué cambió

- Se añadió y ejecutó un caso exploratorio nuevo en Motor U7: `EXPLORATORIO_ANDREW_NG_20261202`.
- La primera corrida (#46821708052) quedó **supersedida**: se corrigió la URL de la fuente institucional vigente del último corte y se volvió a ejecutar el mismo `case_id`. No son dos casos ni dos observaciones independientes.
- Corrida final: [GitHub Actions #46821931594](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/46821931594), SUCCESS; `RECIBO.status=COMPLETED`; 11.361 s.
- Caso público, exploratorio y no ciego. **No es F007, no es calibración y no incrementa n independiente.**

## Antes → ahora (por archivo / función)

- `casos/ejecuciones_exploratorias/EXPLORATORIO_ANDREW_NG_20261202.json` — antes no existía → ahora contiene cinco cortes (2011, 2012, 2014, 2017 y 2026), con fuentes institucionales/primarias. La URL del perfil vigente de Coursera se corrigió a `https://blog.coursera.org/leadership/` en el commit `23f5d11132092f5a6119b68e75ea72a66761c488`.
- `motor/correr_estandar.py` — sin cambios → ejecutado por el workflow U7 existente, con Monte Carlo activado.
- Resultado y recibo — no se añadieron como archivos de trabajo al árbol Git; quedaron en el artefacto `motor-u7-46821931594-1` (ID `15575174088`, 1,740,995 bytes), con entrada, RESULT, RECIBO, manifiesto CEB y ledger.
- El workflow regeneró los manifiestos del paquete en el commit automático `f0ce09290db21866f42a5bae7cbf6392d1569598`; no cambió Engine V5 ni el catálogo.

## Resultado de la corrida

- Monte Carlo: **8,808 simulaciones**, 15 llamadas de observación, 15/15 con métricas presentes y 15/15 convergentes; 0 no convergentes.
- El resultado no emite sigma/error estándar por llamada: `motor.sigma_estado=MEDIDA_O_ESTADO_NO_EMITIDO`. Por tanto, esta corrida acredita la ejecución y convergencia del Monte Carlo vigente, pero **no valida el candado nuevo basado en error estándar y umbral**.
- H1: `30_ambicion`; H2: `tainter_04_colapso_por_simplificacion_forzada`; cierre `FRAGIL`, con margen rank-fusion 0.487494 y tres objeciones.
- Set abierto: 8 hipótesis. La apuesta de trayectoria agrupa 7 en `CONTINUIDAD_ASCENDENTE` y 1 en `MESeta_O_ESTABILIZACION`. El soporte estructural agregado 0.9168301 **no es probabilidad**.
- `confianza_apuesta_u7=61.7%` aparece marcada `calibrada=false`; no interpretarla como probabilidad de acierto.
- Validación predictiva: `NOT_CALIBRATED_NO_CASE_LEVEL_OUTCOMES`.
- CEB: `VERIFIED_FLOW_WITH_ANOMALIES`. Se conservó y verificó un ledger de 32,831 líneas. Anomalías: búsqueda externa de arquetipos desactivada por el modo offline del workflow (etapa opcional) y salida de geometría multicapa persistida sin consumidor observado. `consulta_dirigida` quedó `NO_CONFIGURADO`.

## Hashes canónicos verificados (motor y catálogo)

- Engine canónico SHA-256: `665c39a2861e58772522e91272563260d980908b1d4ab9f7092d3413d0c36082`.
- Catálogo/patrones SHA-256: `d827dcc3882634ec2d21b3a480d0fee811b28d8fa1b73bab04f0af2c2d6667a1`.
- Entrada SHA-256: `5328f2123864846278799ea0c087bc7f982cebcdfec8397bff4d1870b029c886`.
- RESULT SHA-256: `032971b97db1a242e8268d09b88595ca8e63d8d20f5bc61cf0f1617c6109325a`.
- Ledger CEB SHA-256: `555037e4cb7f8cd0aec11d8d26f94c0e4927de2329c897f2a91b1ebf155c0e9b`; manifiesto CEB SHA-256: `3851c20e0637f8cee611b0138c004acbefd35d53cc3d9f86d1697821c936061c`.
- Los hashes de entrada y salida coinciden con los registrados en el recibo. Los hashes de Engine V5 y catálogo coinciden con los canónicos de la rama.

## Pruebas: 0 passed, 0 skipped, 0 failed (suite de tests no ejecutada; 2 ejecuciones del mismo case_id: la primera supersedida y la segunda completada)

- Ejecución U7: 1 caso `COMPLETED`; workflow SUCCESS.
- Monte Carlo: 15/15 llamadas convergentes.
- No se modificaron pesos, Engine V5, catálogo 244, candados ni `main`. No se abrió custodia ni se tocó `destinos_lote_F007.py`.
