# Rodrigo S06 actualizado

Abrir AndinaLog_03B_Modelo_KPI.pbip en Power BI Desktop y actualizar.

Se conserva la ruta de datos original: C:\GIAD\GIAD-M3_datos_sinteticos_v10_silver\. Si cambia, editar el parametro RutaSilver.

Cambios: seis referencias del calendario corregidas; medidas explicitas; cuatro matrices de filtros y controles globales; validaciones de claves de dimensiones; comprobacion estricta de atributos por viaje; descripciones de grano en el modelo.

El calendario activo de inventario usa fecha de salida. Costos mensuales usa la fecha de periodo_mes de la fuente; analizar por mes o año, ya que el importe mensual queda ubicado en ese dia.

Al actualizar, las validaciones detienen la carga si una clave de dimension es vacia o duplicada, o si un viaje tiene orden, camion o producto inconsistente. Corregir la fuente antes de continuar.

Revisar VERIFICACION.md para resultados de los CSV. Seleccionar filas de cada matriz y comprobar el cambio de valores en las matrices relacionadas. Cada dimension filtra solo los hechos relacionados: producto no filtra costos ni inventario filtra flota en sentido inverso.

No se incluyen Excel ni capturas. No se ha ejecutado Power BI Desktop; la carga, el renderizado y las interacciones deben verificarse alli antes de entregar.
