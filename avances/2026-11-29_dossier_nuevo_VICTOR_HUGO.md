# Victor Hugo — dossier retirado por incumplimiento de fecha del primer corte

**Estado de cohorte:** RETIRADO / NO ELEGIBLE para esta reserva. La propuesta fue preliminar y se revoca tras revisar el requisito documental del primer corte.
**Estado documental histórico:** PARCIAL; NO LISTO_ENTRADA; NO ENTRY-ONLY. No pertenece a la lista vigente de 15.
**Unicidad:** el CSV público vigente `casos/fabrica/calibracion_acumulada.csv` no contiene “Victor Hugo” ni “Victor-Marie Hugo”. Tampoco coincide con los ocho sujetos originales F007, los diez candidatos que conservo ni los nombres comunicados del segundo agente. La ausencia frente a C01–C20 no se certifica aquí: queda pendiente del cotejo privado del custodio, sin abrir custodia ni desenlaces.

## Fechas y cálculo provisional

- Nacimiento: **26-feb-1802**, Besançon.
- Defunción: **22-may-1885**, París (el acta fue levantada el 23-may-1885; separar fecha del evento de fecha de registro).
- Duración: **30,401 días**.
- 90% entero: **27,360 días**.
- **Z90 provisional: 23-ene-1877**.

Cálculo gregoriano: fecha de nacimiento + floor(0.9 × días entre nacimiento y muerte). No congelar hasta cotejar ambos asientos originales y el criterio temporal del protocolo.

## Actas vitales individuales

### Nacimiento
- Archivo: Archives municipales de Besançon / Mémoire Vive.
- Signatura indicada en la FAQ oficial del portal: **1E184**, “Acte de naissance de Victor Hugo, 1802”.
- La publicación patrimonial de Besançon identifica el documento como acta del 26-feb-1802 y explica que está dentro del registro de la primera sección de la ciudad. El documento original debe inspeccionarse y transcribirse directamente; no confundir fecha de redacción republicana (8 ventôse an X) con fecha de nacimiento (el día anterior).
- Enlaces: https://memoirevive.besancon.fr/page/foire-aux-questions ; https://clespourlhistoire.ac-besancon.fr/wp-content/uploads/sites/40/2020/07/mv008.pdf

### Defunción
- Archives de Paris: el portal oficial de la Ville de Paris reproduce como imagen el **acte de décès de Victor Hugo, 22 mai 1885**.
- Localizador de trabajo citado en referencias públicas: **Paris 16e, acte n° 546, registre V4E 7322, vue 14**. El documento de reproducción consultado describe el acta levantada el 23-may-1885 y declara que el fallecimiento ocurrió la víspera, 22-may-1885, a la 1:30 de la madrugada.
- La serie oficial de Archives de Paris conserva actos de defunción de los veinte distritos desde 1860 y señala que la fecha del acta puede diferir de la fecha del evento.
- Pendiente: abrir la imagen oficial del registro V4E 7322, vue 14, y transcribir literalmente número, fecha de evento, hora, domicilio, edad, filiación, declarantes y firmas.
- Enlaces: https://www.paris.fr/pages/historique-missions-fonds-et-collections-d-archives-2353 ; https://archives.paris.fr/archives-numerisees/etat-civil-de-paris/etat-civil-a-partir-de-1860/actes-detat-civil ; referencia de imagen/transcripción auxiliar: https://www.sifresparis.net/files/stage__rayane_3_eme.pdf

## Evidencia primaria fechada por corte

**No construida todavía.** No asigno hechos ni vectores P/A/C a fechas de corte sin cotejar el contrato de cortes aplicable y la pieza primaria concreta. El acta de nacimiento y el acta de defunción fijan los extremos cronológicos; no son por sí mismas evidencia predictiva de los cortes intermedios.

Pistas documentales primarias para investigar, sin admitirlas aún como cortes:
- Ediciones originales de *Odes et poésies diverses* (1822), *Cromwell* (1827), *Hernani* (1830), *Notre-Dame de Paris* (1831), *Les Misérables* (1862), *L'Année terrible* (1872) y otros impresos cuya portada/colofón original pueda fijar la fecha.
- Cartas autógrafas fechadas y conservadas en fondos públicos; discursos parlamentarios contemporáneos y actas oficiales de la Asamblea/ Senado.
- Documentos de exilio y retorno conservados en Hauteville House / Paris Musées, siempre verificando fecha material y que fueran conocidos antes del corte.
Estas son líneas de búsqueda, no evidencia P/A/C ya validada.

## Piezas pendientes para admisión
1. Inspeccionar y transcribir el acta de nacimiento 1E184, incluidos fecha de declaración, fecha de nacimiento, filiación y sección.
2. Inspeccionar y transcribir el acta de defunción V4E 7322, acto 546, vista 14; resolver cualquier discrepancia entre evento y registro.
3. Confirmar Z90 con ambas fechas originales y regla exacta de cómputo; congelar solo después.
4. Obtener la tabla de cortes exigida por la versión vigente de la gate y construir evidencia primaria individualizada para cada corte, con fecha del hecho, fecha de la fuente, URL/signatura, tipo de fuente y disponibilidad en Z.
5. Justificar P/A/C con los documentos concretos, sin rellenar pesos por intuición.
6. Obtener cotejo nominal independiente de C01–C20 por el custodio, sin abrir ni revelar desenlaces.

**Conclusión:** Victor Hugo es un reemplazo documentalmente prometedor porque se han identificado archivos públicos concretos para ambos extremos vitales, pero los folios aún requieren inspección directa y no hay cortes P/A/C cerrados. Estado PARCIAL; no generar JSON ni entrada-only.


## Decisión de retiro — 2026-11-29
No usar Victor Hugo como sustituto. El acta de nacimiento de Besançon se levantó el 8 ventôse an X (27-feb-1802 Gregorian) y declara que nació el día anterior (26-feb-1802). Como la gate exige que el primer corte cierre exactamente en la fecha de nacimiento y que la fecha del documento primario no sea posterior al cierre, el acta no satisface la fecha documental del primer corte. No se intentará reinterpretar source_date como fecha del evento para eludir la regla. Sustituto provisional: Benjamin Franklin, cuyo registro de bautismo Old South Church está fechado el mismo día del nacimiento bajo Old Style; verificar imagen y conversión calendárica antes de admitir.
