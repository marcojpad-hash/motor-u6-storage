# Avance 2026-12-02 — Especificación del candado Monte Carlo (G_MC)

Rama: `pecas/candado-monte-carlo` (desde `alterno/version-unificada-7`
en `b8d5358`). Documento: `docs/ESPECIFICACION_CANDADO_MONTE_CARLO.md`.

## Qué se hizo

- Especificación formal del candado Monte Carlo como compuerta de
  aceptación: `G_MC = M ∧ V ∧ C ∧ P`, resultado válido solo si `G_MC = 1`.
- Modelo matemático del estimador (media, varianza muestral, error
  estándar), convergencia (`SE_N ≤ ε`, `1.96·SE_N ≤ ε_95`), estabilidad
  entre bloques (`D_k ≤ δ`) y parámetros `θ_MC = (N_min, ε, ε_95)` + `δ`.
- Umbral Bernoulli verificado: N ≥ 9.604 para un margen de un punto
  porcentual al 95 % en el peor caso.
- Suite de pruebas del candado (8 escenarios) + supervivencia de las
  métricas en toda la cadena (motor, procesamiento, `_board()`, JSON,
  CEB, recibo).

## Verificado en el repo local (Pecas, 1-dic-2026)

- `_board()` (`motor/motor/MOTOR_V15_3_NATIVO_V0_9_UNICO.py:658`)
  devuelve solo `{hipótesis: p_final}`; las métricas MC viajan por el
  canal lateral `_MC_AUDIT` y se resumen en la salida (~942–948). Que
  el resumen llegue íntegro hasta JSON, CEB y recibo es parte de la
  suite, no un hecho establecido.
- Las cifras 5.027 / 5.306 simulaciones de corridas exploratorias U7,
  citadas en la sesión del 1-dic, **no se encontraron en este clon**;
  quedan pendientes de confirmar contra los recibos de corrida.
- La matemática del smoke test sintético se verificó a mano
  (SE 0,004948, margen 0,009699 < 0,010 con N = 9.604).

## Qué NO se hizo

- No se tocó el motor canónico, los pesos ni los candados existentes.

## Prueba de integración en U7 real (2-dic-2026, 00:04 CST)

Corrida estándar real `MC_LOCK_PRUEBA_U7_20261202` (Napoleón,
`correr_estandar.py`, venv local, 20,065 s, exit 0, recibo COMPLETED).
Evaluador: `scripts/evaluar_candado_mc.py`. Veredicto:
`docs/VEREDICTO_MC_LOCK_PRUEBA_U7_20261202.json`.

- **G_MC = 0.** M = 1, V = 0, C = 1 (9/9), P = 0.
- V falla porque el motor no emite SE ni IC; P falla porque los
  márgenes por llamada (0,0327–0,0490, Bernoulli peor caso) y el total
  (N = 5.689, margen 0,0130) superan el umbral de 0,01.
- Bloques no evaluables (no se emiten medias por bloque). Cadena: la
  auditoría completa solo sobrevive en el RESULT json (anidada en
  `motor/`); el CEB solo referencia la clave y el recibo solo lleva la
  bandera booleana.
- Lo que falta para que el candado opere: que el motor emita SE/IC por
  estimación y medias por bloque (extender `_MC_AUDIT`), y que recibo
  y CEB lleven los valores. Detalle en el Apéndice B de la
  especificación.
- Las cifras 5.027/5.306 quedan corroboradas en magnitud por el total
  real de esta corrida (5.689).

## Origen

Idea de Marco (1-dic-2026, candados operativos contra el efecto
Forer/Barnum). Formalización por ChatGPT (1-dic-2026).
