# ESPECIFICACIÓN — CANDADO MONTE CARLO (G_MC) PARA U6/U7

**Estado:** ESPECIFICACIÓN FORMAL. No implementada. No modifica el motor
canónico, los pesos ni los candados existentes. Vive separada del motor,
con pruebas propias, hasta validar el diseño.

**Origen:** idea de Marco (1-dic-2026, sesión sobre el efecto Forer/Barnum y
los candados operativos del motor). Formalización matemática por ChatGPT
(1-dic-2026). Verificación local contra el repo por Pecas (1-dic-2026).

**Veredicto:** DISEÑO MATEMÁTICO VIABLE.

---

## 0. Qué es y qué no es

El candado Monte Carlo es una **compuerta matemática de validez**: una
condición verificable que el motor debe satisfacer **antes** de entregar un
resultado válido. Monte Carlo deja de ser una función que el motor *puede*
ejecutar y pasa a ser una condición que el motor *debe* satisfacer.

**Distinción fundamental:** que Monte Carlo converja NO significa que el
resultado sea correcto, ni que esté calibrado. El candado verifica la
**calidad numérica de la estimación** Monte Carlo. NO demuestra que las
hipótesis H1/H2 sean verdaderas, que el motor prediga correctamente ni que
sus probabilidades estén calibradas.

---

## 1. Modelo matemático

El motor produce una estimación mediante simulación Monte Carlo. Cada
simulación genera una observación:

```
X_i,  i = 1, ..., N
```

Estimación final (media muestral):

```
μ̂_N = (1/N) · Σ X_i
```

Varianza muestral:

```
s_N² = (1/(N-1)) · Σ (X_i − μ̂_N)²
```

Desviación estándar:

```
σ_N = s_N
```

Error estándar:

```
SE_N = s_N / √N
```

Esto permite distinguir tres cosas:

- Variabilidad de las simulaciones.
- Incertidumbre de la estimación.
- Estabilidad numérica del resultado.

---

## 2. Condición de convergencia

El candado utiliza un umbral de error absoluto:

```
SE_N ≤ ε
```

Y una segunda condición: el intervalo de confianza debe tener una amplitud
suficientemente pequeña. Para un intervalo aproximado del 95 %:

```
IC_95% = [ μ̂_N − 1.96·SE_N ,  μ̂_N + 1.96·SE_N ]
```

Por tanto:

```
1.96·SE_N ≤ ε_95
```

Esta segunda condición es más interpretable: establece cuánto puede variar
la estimación por incertidumbre de muestreo.

---

## 3. Umbral y cantidad de simulaciones

Si el resultado representa una probabilidad y cada simulación produce un
resultado Bernoulli:

```
SE_N = √( p̂(1 − p̂) / N )
```

En el peor escenario (p̂ = 0.5):

```
SE_N ≤ 0.5 / √N
```

Para conseguir un margen de error aproximado de un punto porcentual al 95 %:

```
N ≥ 1.96² · 0.25 / 0.01² = 9604
```

**Nota de verificación (Pecas, 1-dic-2026):** las corridas exploratorias
anteriores de U7 se citaron en la sesión del 1-dic con 5.027 y 5.306
simulaciones. Esas cifras **no se encontraron en este clon** y quedan
pendientes de confirmar contra los recibos de corrida antes de usarse como
línea base. No debe confundirse que hayan convergido bajo su criterio
actual con que satisfagan una precisión de un punto porcentual al 95 %.
La fórmula anterior solo corresponde al caso Bernoulli; si las simulaciones
producen variables continuas, debe utilizarse su varianza real.

---

## 4. El candado como función de aceptación

```
G_MC = 1  si todas las condiciones se cumplen
       0  en cualquier otro caso
```

Con:

```
G_MC = M ∧ V ∧ C ∧ P
```

Donde:

- **M:** Monte Carlo está activado y es obligatorio.
- **V:** las métricas están presentes y son numéricamente válidas.
- **C:** se cumple el criterio de convergencia.
- **P:** se cumple la precisión mínima exigida.

El resultado del motor queda condicionado:

```
R_válido = R_motor   si G_MC = 1
           ∅         si G_MC = 0
```

Es decir, el motor no puede presentar como resultado válido una estimación
que no haya superado el candado.

---

## 5. Condición adicional: estabilidad entre bloques

Comprobación independiente. Se dividen las simulaciones en bloques
consecutivos y se calculan sus medias:

```
μ_1, μ_2, ..., μ_k
```

Se mide la diferencia entre los dos últimos bloques:

```
D_k = |μ_k − μ_{k-1}|
```

Se exige:

```
D_k ≤ δ
```

Esto detecta resultados que todavía están desplazándose entre bloques,
aunque el error estándar global parezca pequeño.

Importante: esta condición no sustituye el error estándar ni garantiza
ausencia de sesgo. Es una prueba complementaria.

---

## 6. Suite de pruebas del candado

La prueba debe demostrar que el motor realmente obedece la compuerta.

| Escenario | Resultado exigido |
|---|---|
| MC desactivado | Rechazo |
| Métricas ausentes | Rechazo |
| Valores NaN o infinitos | Rechazo |
| Simulaciones insuficientes | Rechazo |
| Error estándar superior al umbral | Rechazo |
| No convergencia | Rechazo |
| Todas las condiciones satisfechas | Aceptación |
| Se modifica la semilla | Nueva ejecución reproducible con esa semilla |

También debe comprobarse que el resultado y sus métricas sobreviven a toda
la cadena de salida: motor, procesamiento, `_board()`, JSON, CEB y recibo.

**Estado verificado en el repo local (Pecas, 1-dic-2026):** en
`motor/motor/MOTOR_V15_3_NATIVO_V0_9_UNICO.py`, `_board()` devuelve solo
`{hipótesis: p_final}`; las métricas Monte Carlo viajan por el canal
lateral `_MC_AUDIT`, que se resume en la salida (líneas ~942–948:
`status`, `total_simulations`, `converged_calls`, `nonconverged_calls`,
`calls`). Que ese resumen llegue íntegro hasta JSON, CEB y recibo es
parte de lo que la suite debe verificar; no es un hecho establecido.

---

## 7. Parámetros

No se fija todavía un umbral universal de simulaciones. Se separan tres
parámetros:

```
θ_MC = (N_min, ε, ε_95)
```

- **N_min:** mínimo de simulaciones.
- **ε:** tolerancia del error estándar.
- **ε_95:** margen de incertidumbre permitido.

Y se agrega **δ** para estabilidad entre bloques.

Los valores definitivos deben justificarse mediante pruebas y el
comportamiento estadístico del estimador, no elegirse porque 5.000 o
10.000 simulaciones parezcan suficientes.

---

## Apéndice A. Smoke test del diseño matemático (sintético)

**Caso:** `MC_LOCK_SMOKE_BERNOULLI_20261201_01` (ChatGPT, 1-dic-2026).

Muestra sintética Bernoulli, semilla fija `20261201`, N = 9.604
simulaciones.

| Métrica | Resultado |
|---|---|
| Simulaciones | 9.604 |
| Probabilidad estimada | 0,621928 |
| Desviación estándar muestral | 0,484931 |
| Error estándar | 0,004948 |
| Margen aproximado al 95 % | 0,009699 |
| Umbral permitido | 0,010000 |

Control positivo: **pasó** (margen por debajo del umbral).

Control negativo, solo 100 simulaciones: error estándar 0,050091, margen
aproximado al 95 % 0,098178 → **rechazo por muestra insuficiente**.

**Qué demuestra y qué no:**

- EJECUTADO: cálculo Monte Carlo sintético y evaluación de ambos controles.
- VERIFICADO: el criterio numérico distingue una muestra que satisface el
  umbral de otra que no lo satisface.
- NO EJECUTADO: una corrida real de `motor/correr_estandar.py` en U7.
- NO MODIFICADO: repositorio, pesos, Engine V5, catálogo 244 ni registros
  de casos.
- NO CONTABILIZADO: no es un caso real del motor ni una calibración.

La conexión GitHub disponible para esa sesión permitía leer y escribir
archivos, pero no ejecutar el entorno Python del repositorio ni disparar
Actions (la aplicación GitHub no tiene permiso `Workflows`, según la
memoria del proyecto). La prueba de integración del candado en U7 queda
pendiente y debe correrse en el entorno local (VM), donde sí existe el
venv del motor.

---

## Apéndice B. Prueba de integración en U7 real (Pecas, 2-dic-2026)

**Caso:** `MC_LOCK_PRUEBA_U7_20261202`. Entrada:
`casos/fabrica/cola/CAL_F001_01_NAPOLEON/entrada.json`. Corrida estándar
real con `motor/correr_estandar.py` en el venv local (20,065 s, exit 0,
recibo `COMPLETED`). H1 `31_conflicto_con_un_dios`, H2 `30_ambicion`.
Evaluador: `scripts/evaluar_candado_mc.py`. Veredicto completo en
`docs/VEREDICTO_MC_LOCK_PRUEBA_U7_20261202.json`.

| Componente | Resultado |
|---|---|
| M (MC activo y obligatorio) | 1 — MC on; `--no-mc` bloqueado en corridas estándar |
| V (métricas presentes y válidas) | 0 — presencia 9/9, pero el motor NO emite SE ni IC |
| C (convergencia, criterio del motor) | 1 — 9/9 llamadas convergidas |
| P (precisión 1pp al 95 %, Bernoulli peor caso) | 0 — márgenes por llamada 0,0327–0,0490; total (N = 5.689) 0,0130, todos > 0,01 |
| Bloques (medias por bloque) | no evaluable — no se emiten |
| G_MC | **0 → R_válido = ∅** |

Cadena de salida: la auditoría completa SÍ sobrevive en el RESULT json
(anidada en `motor/monte_carlo_audit`); el ledger CEB solo referencia la
clave, sin los valores; el recibo solo lleva la bandera booleana
`monte_carlo: true`.

**Lectura:** el candado no puede operar como compuerta sobre la salida
actual de U7. Lo que falta no es más simulaciones en abstracto, sino que
el motor emita SE/IC por estimación y medias por bloque (extender
`_MC_AUDIT`), y que recibo y CEB lleven los valores de la auditoría.
La convergencia del motor (9/9) no es la precisión del candado: es
exactamente la distinción del §0.

**Corroboración:** el total real de esta corrida (5.689 simulaciones en
9 llamadas de 400–900) es del mismo orden que las cifras 5.027/5.306
citadas en la sesión del 1-dic; esas cifras quedan corroboradas en
magnitud, no como valores exactos de una corrida concreta.


---

## Apéndice C. Parámetros operativos definitivos (corrección de Marco, 2-dic-2026)

Este apéndice sustituye la lectura de N_min como mínimo universal de la sección 7. No existe un N fijo de aceptación ni una orden de ejecutar un millón de simulaciones.

- Estabilidad entre los dos últimos bloques: δ = 0.01.
- Error estándar: ε = 0.005. Así, 1.96 × SE ≤ 0.0098, dentro del margen de un punto porcentual al 95 %.
- Tamaño de bloque implementado: 100 simulaciones. Permite comprobar estabilidad después de 200 simulaciones y conserva resolución suficiente para las corridas actuales (400–1.100 por estimación).
- Techo: 9.604 simulaciones por estimación, exclusivamente como límite superior del peor caso Bernoulli p=0.5. Si no se satisfacen ambos criterios al llegar al techo, la estimación queda no convergida y G_MC=0.

Después de cada bloque, desde el segundo, se calcula la media del bloque, la diferencia absoluta respecto al bloque anterior y el SE muestral global. La primera iteración que satisface simultáneamente D_k ≤ 0.01 y SE_N ≤ 0.005 detiene esa estimación. Se registra N real, todas las medias de bloque, SE, IC aproximado del 95 %, bloque de estabilización y motivo de parada. El motor canónico Engine_V5_CANONICO_SOLO.py permanece intacto; el adaptador U6 invoca su rutina original en bloques acotados y combina los momentos devueltos.
