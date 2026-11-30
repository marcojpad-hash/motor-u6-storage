# 2026-11-29 — Seguimiento documental prioritario Z90 (Monet, Austen, Kahlo, Wilson)

**Rama:** `alterno/cameo-pesos`  
**Alcance:** cuatro dossiers priorizados por la pista concreta señalada por Pecas.  
**Resultado:** 4 dossiers actualizados y verificados; 0 completos para entry-only.

## Hallazgos y límites

### Claude Monet
- AGORHA/INHA especifica la referencia del acta de nacimiento reconstruida: Archives de Paris, **V3E/N1641**. No se obtuvo imagen del acta.
- Archives de Paris explica que el estado civil anterior a 1860 fue destruido en gran parte en 1871 y solo reconstruido parcialmente; parte del material auxiliar se consulta en sala.
- No se obtuvo el acta de defunción de Giverny/Vernon. AGORHA y la Fondation Claude Monet dan 5-dic-1926; la discrepancia con 6-dic-1926 no se resuelve sin el acta. Archives de l’Eure limita en general los registros en línea a 1924, con excepciones para registros separados de defunciones.
- Estado: no completo; acta de nacimiento no inspeccionada, defunción no localizada, cortes y P/A/C incompletos.

### Jane Austen
- Se identificó el diario/pocket-book contemporáneo de Mary (Lloyd) Austen, Hampshire Record Office **23M93/62/1/8**. La transcripción del asiento del 18-jul-1817 registra el fallecimiento poco después de las 4:30 a. m. El original no fue cotejado directamente en esta sesión.
- Hampshire Archives identifica y publica una fotografía del diario en un artículo de archivo, pero la página aparece privada al abrirla.
- Winchester College confirma que el borrador manuscrito de Henry Austen para la lápida está en Fellows’ Library; no se obtuvo la reproducción íntegra del manuscrito ni el asiento original del registro de entierros de la catedral.
- Estado: no completo; fuente primaria identificada por signatura, falta inspección del original y registro de entierro/defunción; cortes y P/A/C incompletos.

### Frida Kahlo
- Se mantuvo el enlace histórico al acta de nacimiento del Registro Civil CDMX (4-ago-1907) y se encontró una segunda descripción periodística del asiento, que refiere nacimiento 6-jul-1907 a las 8:30 a. m. No se recuperó el documento original ni se asignó número de acta/foja no verificado.
- El artículo del AGN sobre documento de Kahlo se refiere a su alta como profesora en SEP en 1929, no al acta de nacimiento.
- Estado: no completo; acta de nacimiento no inspeccionada, acta de defunción pendiente, cortes y P/A/C incompletos.

### Woodrow Wilson
- Woodrow Wilson Presidential Library identifica la Wilson Family Bible (American Bible Society, 1846) como parte de su colección.
- Se inspeccionó la reproducción fotográfica de la página manuscrita «Births. Family Records» publicada por la institución; la entrada de Thomas Woodrow Wilson registra nacimiento en Staunton el 28-dic-1856 a las 12¾ de la noche.
- Falta obtener la signatura/caja exacta y una imagen de alta resolución o cotejo presencial, además del registro original de defunción y documentos para los demás cortes.
- Estado: no completo; evidencia primaria de nacimiento en reproducción, sin acta civil ni acta de defunción; cortes y P/A/C incompletos.

## Recibos de actualización verificados

| Sujeto | Commit | Ruta |
|---|---|---|
| Claude Monet | `e136d1be4cb8fab600a732a77f634700d44292ef` | `avances/2026-11-29_ChatGPT_dossier_11_claude_monet_Z90.md` |
| Jane Austen | `c5bf342721a1166f412208035aeb735582603fd5` | `avances/2026-11-29_ChatGPT_dossier_13_jane_austen_Z90.md` |
| Frida Kahlo | `939d1cb88fb89d1af4e945002963ca56e8e0bb3f` | `avances/2026-11-29_ChatGPT_dossier_09_frida_kahlo_Z90.md` |
| Woodrow Wilson | `a1c474375c2c7d7cdbae634b225e11e072e66984` | `avances/2026-11-29_ChatGPT_dossier_06_woodrow_wilson_Z90.md` |

Los cuatro blobs se verificaron después de actualizar el directorio `avances/`.

## Corrección F007 publicada en issue #465
Comentario: https://github.com/marcojpad-hash/agente-cero-costo/issues/465#issuecomment-7266580202

- Marie Curie permanece entre los ocho originales de F007.
- JFK queda fuera como sustituto; solo candidato independiente.
- Zola queda retirado, conforme al comentario 7266516417.

## Restricciones
Darwin permanece fuera. No se abrió custodia ni desenlaces, no se re-corrieron C01–C20, no se modificó el motor, pesos, candados ni PR #41. No se crearon entradas `entrada.json` ni se asignaron vectores P/A/C sin evidencia suficiente.
