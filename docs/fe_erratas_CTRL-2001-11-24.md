# Fe de erratas documental · CTRL-2001-11-24

Fecha: 21 de diciembre de 2026 (UTC−6). Alcance exclusivamente documental.
Esta nota acompaña al catálogo histórico y a sus productos; no los reemplaza.

El episodio `CTRL-2001-11-24` se clasificó históricamente como tormenta de control
sin afectación documentada encontrada. Esa descripción no debe utilizarse como
evidencia de ausencia de afectación: **Central Maine Power registró una corriente
geomagnéticamente inducida máxima de 89.9 A y el disparo de los bancos de filtros
del compensador estático de Chester** el 24 de noviembre de 2001.

La fuente es **S02**: Foundation for Resilient Societies, *Comments of the
Foundation for Resilient Societies*, presentado el 1 de mayo de 2013 ante FERC,
expediente **RM12-22-000**. En la página 6 del PDF (página impresa 6), tabla
*Top 10 GMD Events for Central Maine Power—1991 to 2013*, fila de rango 4,
figuran `89.9`, `SVC Trip`, `11/24/2001` y el comentario
«Chester SVC filter banks trip». El contexto de la página 5 atribuye los registros
a CMP y señala su divulgación el 21 de marzo de 2013. Se verificó el texto del
[documento reproducido por la Foundation](https://www.resilientsocieties.org/uploads/5/4/0/0/54008795/20130502-5065_28365332_.pdf#page=6)
y su correspondencia con [S02 en nuestra investigación](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s02).

La evidencia procede de registros empresariales retrospectivos reproducidos por
un tercero. Acredita el registro operativo descrito; no cuantifica pérdidas
financieras, duración de una interrupción ni una respuesta bursátil causal.
No debe trasladarse la fecha de divulgación de 2013 a un supuesto anuncio
contemporáneo de 2001.

Se mantienen sin cambios el identificador `CTRL-2001-11-24`, la clasificación
histórica de `datos/eventos/afectaciones_ev.csv`, la maestra de eventos, el
catálogo `resultados/tabla_18_catalogo_episodios.csv` y su vista Markdown, las
tablas físicas/documentales, cuadernos, figuras históricas y manifiestos.
El prefijo `CTRL` es una clave de trazabilidad, **no una afirmación vigente de
ausencia de afectación**. Las leyendas históricas «control (sin afectación)» de
los productos exploratorios deben leerse junto con esta fe de erratas y no
reutilizarse sin esa advertencia en el reporte.

B3 usa la **serie continua** de Dst y AE agregada sobre intervalos financieros
elegibles de cierre a cierre UTC, y no una muestra seleccionada por episodios
documentados o por la etiqueta `control`. Sus regresores se construyen a partir
del mínimo Dst y máximo AE del intervalo, con bisagras independientes D100/A1000.
La rectificación no introduce ni elimina intervalos, empresas, precios u horas,
ni modifica los extremos físicos, umbrales, matrices, coeficientes o inferencia.
El catálogo interviene en la contextualización y representación documental;
su etiqueta no determina la muestra ni la estimación. Por ello se conserva B3
congelado, sin reestimar ni regenerar los productos históricos.

Para la redacción, describir el episodio como **afectación operativa documentada
por CMP, con identificación histórica CTRL-2001-11-24**. Mantener separados el
registro histórico y su lectura rectificada; no sumar una nueva fila al catálogo
ni anunciar que se ha reconstruido su clasificación.

Las huellas anteriores y la comprobación de integridad de esta intervención
están en [la auditoría de cierre](../resultados/reporte_final/auditoria/integridad_antes.json)
y se contrastan con `codigo/validar_cierre_academico.py`.
