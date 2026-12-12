# 2026-12-12 — ChatGPT

## Qué cambió

Se repararon cuatro fallos reportados en la rama de trabajo derivada de `alterno/cameo-pesos`. Se añadieron pruebas de regresión y se actualizó `motor/SHA256SUMS_MOTOR.txt`.

Rama de integración: `pecas/reparacion-cuatro-fallos-20261212`.
Destino previsto: `alterno/cameo-pesos`.

## Antes → ahora (por archivo / función)

- `motor/u7/confianza_apuesta_u7.py::_obtener_cocina_abajo` — antes B6 solo leía la raíz y podía iterar `"NO_APLICA"` como si fuera una colección de filas; ahora recupera la lista raíz o anidada en `movimiento_de_fondo`, descarta filas que no sean diccionarios y protege la lectura de `inverso`.
  - sha256 antes: `6527284aae4ae9829cbf5b4b0fff0ffcf591487250b34afa04b92218e84737c9`
  - sha256 después: `7b62e54f016e1758c77e9729423c5cb192ff7cc403df09cda4190a55d3a8105e`

- `motor/motor/predictibilidad_set_021.py::set_necesario_suficiente` — antes familias de `banda_casi_igualdad` ausentes de `candidates` podían romper el ordenamiento y el acceso a la inversión; ahora se conservan en una traza explícita, pero solo candidatas con inversión calculada entran al set. El orden usa índice seguro y desempate por nombre.
  - sha256 antes: `1d1ac27244ac50bdd086ebf5655671631db986ed9eda28ea5873f7682b13053d`
  - sha256 después: `6f3de836bd70ef080cfa49ffbc65931ccbe31e0c1eb3280757d139a284a76d33`

- `motor/motor/geometria_multicapa/v153_convergencia_multinivel_v0_3.py::normalizar_serie_tusi` — se añadió una normalización común para longitudes, `None`, `NaN`, política explícita y valores infinitos. Las funciones agregada y local la aplican antes de calcular; se preserva la distinción matemática entre ambas métricas.
  - sha256 antes: `6db9d614dcf16640340f7856c6261ac06d0fa5e0e8f8b506a2fb2ac1b1b86313`
  - sha256 después: `b6b8a556a40a041f0c522a3ff7d6f01d28e4c6446b94ca1563726f1aab6e75b2`

- `motor/motor/geometria_multicapa/adaptador_convergencia_real_v1.py::tabla` — antes el TUSI local sustituía `None` por cero mientras el motor excluía pasos; ahora ambos reciben las mismas series ya alineadas, también para las permutaciones nulas.
  - sha256 antes: `0cbfacf280bf420005afbb1f77ad6869689d9408fc3298b6c836a4386d63e5e2`
  - sha256 después: `b70e87aa2f50674b8bbd67ea5d9329c31ca815b61f383a9fc929f0441003419d`

- `motor/motor/stinkbox_transport_v0_2.py::capture_and_transport` — antes devolvía una ruta aunque el vault no existiera; ahora `vault_path` es `None` si no hay archivo regular y se exponen `persisted`, `exists` y `noop` coherentes con su existencia.
  - sha256 antes: `7b9f761299ce21acb50f4859a31c852f6a28bec792fc3b8f3e021b8abfbdb161`
  - sha256 después: `1c2a71ecabc02ef81f4507ce3f522dbef4446fb652089eee93fe657f7a2a5202`

- `motor/tests/test_regresiones_cuatro_fallos.py` — se añadieron siete pruebas que cubren fallback raíz/anidado y `NO_APLICA`, familia fuera de candidatas, alineación TUSI con `None/NaN`, validaciones y vault inexistente/existente. El caso StinkBox vacío aísla el archivo de tokens descubiertos del repositorio para que el fixture represente un store realmente vacío.
  - sha256 después: `6d69ffadee4dea36c7f7c7fc3f1b04eed65e381500b608a19fceb6a935d4fddf`

- `motor/tests/test_confianza_apuesta_u7.py` — importa las siete pruebas nuevas para que el workflow contractual existente las recoja sin modificar el workflow (sin permiso de escritura sobre Actions).
  - sha256 después: `cc34d16cbcbcfbc5f0d6cc394b68b2c8bcae08face0f117fc556ce9bfb4be2f2`

- `motor/SHA256SUMS_MOTOR.txt` — se actualizaron los hashes de los cinco módulos y se añadió el hash de la nueva suite de regresión.

## Hashes canónicos verificados (motor y catálogo)

- Engine V5: `665c39a2861e58772522e91272563260d980908b1d4ab9f7092d3413d0c36082` (30,507 bytes).
- Catálogo 244: `d827dcc3882634ec2d21b3a480d0fee811b28d8fa1b73bab04f0af2c2d6667a1` (123,937 bytes).

Ambos hashes coinciden con el manifiesto y las reglas del repositorio. No se modificaron.

## Pruebas y CI

- Workflow **Motor runner contract tests**, run #124 (`48951139459`), disparado por PR #43 sobre la integración de PR #42: **SUCCESS**.
- Pytest contractual ejecutó la suite completa configurada por el workflow, incluyendo las siete regresiones nuevas importadas desde `test_confianza_apuesta_u7.py`: **164 passed, 0 failed, 90.10 s**.
- Los ocho pasos del job terminaron correctamente. También pasaron la regeneración e inspección de manifiestos, la carga del artefacto de verificación y el registro de hashes SHA-256.
- Artefacto de manifiestos: [motor-u6-manifests-48951139459](https://github.com/marcojpad-hash/motor-u6-storage/actions/runs/48951139459/artifacts/16606498996).
- Run #119 (`48950530407`) era anterior a la conexión de las siete regresiones y no se usa como evidencia de esta validación final.

La validación CI final queda acreditada por el run #124. La regeneración de manifiestos se inspeccionó y se subió como artefacto de Actions; no se incorporaron automáticamente los archivos regenerados al repositorio. Engine V5 y el catálogo 244 permanecen sin cambios en el parche de reparación.

## Commits de implementación

- `5ab59e76383e27cbeb004da80d292d4bb24b2060` — confianza.
- `c8277147538c3398549d78efa037d2667564bd6e` — predictibilidad.
- `a8eafa0d1168df21581d5a72a9634b855b56e161` — normalización TUSI.
- `a04c1332a3447c4373b78cf298e35d9a095c2282` — adaptador TUSI.
- `a76aae6116d52a3a2f050c75eda30e8fdbd2dd5f` — StinkBox.
- `f00081cfbc2ccb71b4f1fb537653d308fea3aa50` — pruebas de regresión.
- `e07bcf1d23899ee81397d89a86c5a1869e0dc204` — manifiesto SHA-256.

Estado: **INTEGRADO Y VALIDADO** mediante PR #42 en `alterno/cameo-pesos`, merge commit `511deab43689366040a768673b819fc0ccaa8f3f`. El run #124 ejecutó la suite contractual con las siete regresiones incluidas: 164 passed, 0 failed.
