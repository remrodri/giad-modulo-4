# Guion de demostración del proyecto Power BI

**Proyecto:** AndinaLog — Grupo 06 — Subcaso 03B  
**Archivo:** `M4_Equipo06_Proyecto_PowerBI_v02.pbip`  
**Duración sugerida:** 8 a 10 minutos

## 1. Preparación antes de exponer

1. Abrir el proyecto y esperar a que carguen todos los objetos visuales.
2. Verificar que no existan mensajes de error.
3. Dejar los filtros en **Todos**.
4. Contraer los paneles de Filtros, Visualizaciones y Datos para ampliar el informe.
5. Comenzar en la página **Resumen ejecutivo**.

---

## 2. Introducción

### Qué decir

> Buenas tardes. Somos el Grupo 06 y presentamos el proyecto de análisis de AndinaLog correspondiente al subcaso 03B. El proyecto apoya dos decisiones: mejorar la rotación de productos refrigerados para evitar despachos vencidos y evaluar qué regla de alerta térmica conviene probar en los transportes de frío.

> La versión final amplía la preentrega con un análisis gerencial, una simulación What-if de rotación, evidencia FEFO, comparación de reglas térmicas, control operativo, validación de indicadores y documentación técnica del modelo.

---

## 3. Resumen ejecutivo

### Qué hacer

1. Abrir **Resumen ejecutivo**.
2. Señalar la tarjeta **Alerta preventiva desde: 30 días**.
3. Señalar el bloque **Situación actual de los refrigerados**.
4. Señalar el bloque **Riesgo, impacto y oportunidad de mejora**.
5. Señalar la decisión solicitada.
6. Señalar brevemente la tabla inferior.

### Qué decir

> Esta página resume el principal problema y la decisión solicitada. Durante el periodo analizado se despacharon 2.653 lotes refrigerados. De ellos, 1.069 salieron vencidos, equivalentes aproximadamente al 40,3 %.

> El valor histórico despachado vencido asciende a Bs 58,94 millones a costo. Este monto representa exposición histórica y no un ahorro garantizado.

> También identificamos 154 incumplimientos de rotación FEFO. Por ello proponemos generar una alerta preventiva desde el día 30, aplicar FEFO y bloquear el despacho de lotes vencidos.

> Los 30 días dejan una ventana de gestión antes de alcanzar los 45 días de permanencia asociados al vencimiento de los refrigerados.

### Aclaración

En esta página la recomendación de **30 días es fija**. No se modifica durante la exposición. Las alternativas se evalúan en la página del escenario What-if.

---

## 4. Escenario What-if de rotación de refrigerados

### Qué significa What-if

> Un escenario What-if permite responder “¿qué ocurriría si cambiamos una condición?”. En este caso modificamos la cantidad máxima de días que un lote refrigerado puede permanecer en almacén antes de generar una alerta.

> El escenario no modifica los datos históricos. Utiliza esos datos para simular diferentes reglas de actuación y comparar la anticipación obtenida con la carga operativa generada.

### Qué representa el parámetro

El control **Días máximos para generar alerta** permite seleccionar valores entre 25 y 44 días:

- Un valor menor genera la alerta antes.
- Un valor menor ofrece más tiempo para actuar.
- Un valor menor también genera más casos para revisar.
- Un valor mayor genera menos alertas.
- Un valor mayor deja menos tiempo para evitar el vencimiento.
- La propuesta inicial es **30 días**.

### Qué hacer

1. Abrir **Escenario de rotación de refrigerados**.
2. Dejar inicialmente:
   - Días máximos: **30**.
   - Centro de distribución: **Todos**.
3. Señalar la primera fila de tarjetas.
4. Señalar la segunda fila de tarjetas.
5. Señalar la tabla de lotes refrigerados.
6. Cambiar el parámetro a **25 días**.
7. Observar especialmente **Lotes que activan la alerta**.
8. Cambiar el parámetro a **40 o 44 días**.
9. Comparar nuevamente la cantidad de alertas.
10. Regresar el parámetro a **30 días**.
11. Seleccionar **Tarija** en el filtro de centro.
12. Observar cómo se restringen las tarjetas y la tabla.
13. Restablecer el centro en **Todos**.

### Explicación de la primera fila

> La primera fila representa la situación histórica: lotes refrigerados despachados, lotes vencidos, porcentaje vencido y valor histórico despachado vencido. Estos resultados describen lo que realmente ocurrió y no deben cambiar cuando se modifica el parámetro.

### Explicación de la segunda fila

> La segunda fila presenta los resultados calculados para el escenario seleccionado.

- **Lotes potencialmente salvables:** vencidos que habrían recibido una alerta antes de vencer.
- **Vencidos residuales:** casos que permanecerían fuera del alcance del escenario.
- **Lotes que activan la alerta:** cantidad total de lotes que requerirían revisión.
- **Exposición potencialmente protegible:** No representa un ahorro garantizado. Indica cuánto valor podría quedar bajo gestión preventiva si se aplican la alerta, FEFO y el bloqueo de despachos vencidos. El ahorro real se debe comprobar durante el piloto.

### Caso What-if 1: alerta temprana

Seleccionar **25 días**.

### Qué decir

> En este primer caso adelantamos la alerta al día 25. Se identifican más lotes y se dispone de más tiempo para gestionarlos. La desventaja es que aumenta la cantidad de casos que el equipo operativo debe revisar.

### Caso What-if 2: escenario recomendado

Seleccionar **30 días**.

### Qué decir

> El escenario de 30 días busca un equilibrio. Mantiene una ventana aproximada de 15 días antes de alcanzar los 45 días observados en los refrigerados, sin generar la máxima cantidad posible de alertas.

### Caso What-if 3: alerta tardía

Seleccionar **40 o 44 días**.

### Qué decir

> En este caso la alerta se genera más tarde. Disminuye la cantidad de lotes que requieren revisión, pero queda muy poco tiempo para aplicar FEFO, priorizar la salida o bloquear un despacho vencido.

### Por qué algunos indicadores permanecen iguales

> Dentro del rango de 25 a 44 días, los lotes vencidos pueden seguir siendo identificados antes del vencimiento. Por eso “Lotes potencialmente salvables” puede permanecer constante.

> El indicador que muestra con mayor claridad el efecto del parámetro es “Lotes que activan la alerta”. Un límite temprano incorpora más lotes y un límite tardío incorpora menos.

### Explicación de la tabla

> La tabla permite revisar la evidencia individual del escenario: lote, centro, fechas de ingreso, salida y vencimiento, días en almacén y condición de vencimiento.

### Aclaración metodológica

> Esta es una simulación histórica, no una predicción ni un ahorro garantizado. Supone que después de recibir la alerta existe una intervención efectiva mediante FEFO, priorización o bloqueo del despacho vencido.

> El beneficio real debe comprobarse mediante un piloto que registre alertas generadas, alertas atendidas, lotes rotados y lotes efectivamente salvados.

### Conclusión de la página

> El escenario muestra el equilibrio entre anticipación y carga operativa. Por ello recomendamos iniciar el piloto con una alerta desde el día 30 y ajustar el límite con evidencia real.

---

## 5. Alertas de temperatura

### Qué hacer

1. Abrir **Alertas de temperatura**.
2. Dejar el centro en **Todos**.
3. Señalar las tres reglas evaluadas.
4. Recorrer las columnas **Precisión**, **Cobertura** y **Falsas alertas**.
5. Señalar la recomendación del piloto.
6. Señalar la conclusión sobre la merma.

### Qué decir

> Evaluamos tres reglas para anticipar desviaciones térmicas.

> La desviación actual es la regla más precisa: alcanza 90 % de precisión y 81,3 % de cobertura.

> La variación superior a 0,5 °C en 30 minutos es la señal más débil: alcanza 36,7 % de precisión y solo 18,5 % de cobertura.

> La regla combinada obtiene la mayor cobertura, 91,3 %, pero reduce la precisión a 69,1 % y genera una mayor cantidad de falsas alertas.

> Por eso recomendamos probar la regla combinada en un piloto, agrupando alertas repetidas y registrando cuáles fueron atendidas.

> La merma fue prácticamente igual en lotes relacionados con viajes con desviación térmica, 7,57 %, y sin desviación, 7,59 %. Por tanto, las alertas térmicas deben justificarse por calidad y cumplimiento, no por reducción de merma.

---

## 6. Evidencia de rotación FEFO

### Qué hacer

1. Abrir **Evidencia de rotación FEFO**.
2. Señalar las dos tarjetas superiores.
3. Señalar la tabla filtrada con los casos afectados.
4. Señalar la columna **Oportunidad antes de vencer**.

### Qué decir

> FEFO significa “primero en expirar, primero en salir”. Existe un incumplimiento cuando se despacha un lote con vencimiento posterior mientras había otro lote del mismo producto y centro que vencía antes.

> Identificamos 154 incumplimientos. Dentro de ellos, 121 corresponden a lotes vencidos que pudieron haber sido priorizados oportunamente.

> Los 121 casos son un subconjunto de los 154 incumplimientos y no deben sumarse como un beneficio independiente.

> La tabla permite revisar el lote, producto, centro y fechas que sustentan cada caso.

---

## 7. Control operativo y demostración de colores

### Qué hacer inicialmente

1. Abrir **Control operativo**.
2. Dejar todos los filtros en **Todos**.
3. Señalar los tres grupos de indicadores:
   - Viajes con desviación térmica.
   - Merma.
   - Lotes despachados vencidos.
4. Explicar que los colores se calculan automáticamente.

### Qué decir

> Esta página permite realizar seguimiento operativo de tres indicadores. Los colores no están asignados manualmente: se recalculan según los datos y los filtros aplicados.

- **Verde — En meta:** el resultado cumple el límite definido.
- **Ámbar — Seguimiento:** supera la meta y requiere supervisión.
- **Rojo — Intervención requerida:** supera el límite crítico.

### Configuración para mostrar los tres colores

Aplicar los siguientes filtros:

- **Año:** Todos.
- **Centro:** Tarija.
- **Categoría logística:** Todos.
- **Tipo de camión:** Congelado.
- **KPI tendencia:** Todos.

### Resultados esperados

| Indicador | Resultado aproximado | Estado |
|---|---:|---|
| Viajes con desviación térmica | 9,86 % | Verde — En meta |
| Merma | 7,19 % | Ámbar — Seguimiento |
| Lotes despachados vencidos | 13,17 % | Rojo — Intervención requerida |

### Explicación del verde

Señalar **Viajes con desviación térmica**.

> Para los camiones congelados de Tarija, el porcentaje de viajes con desviación es aproximadamente 9,86 %. Como se encuentra por debajo de la meta máxima del 10 %, el indicador cambia automáticamente a verde y muestra “En meta”.

### Explicación del ámbar

Señalar **Merma**.

> La merma se encuentra aproximadamente en 7,19 %. Supera la meta del 5 %, pero permanece en el rango intermedio definido. Por ello aparece en color ámbar y requiere seguimiento.

### Explicación del rojo

Señalar **Lotes despachados vencidos**.

> El porcentaje de lotes despachados vencidos es aproximadamente 13,17 %, muy superior a la meta máxima del 1 %. Por ello aparece en rojo y solicita una intervención.

### Demostrar que el color es dinámico

1. Cambiar **Tipo de camión** nuevamente a **Todos**.
2. Observar cómo cambia el indicador de viajes.
3. Seleccionar **Congelado** en **Categoría logística**.
4. Observar el cambio de los indicadores vinculados con inventario.
5. Restablecer todos los filtros a **Todos**.

### Qué decir

> El tablero no utiliza colores decorativos. Cada color comunica el nivel de atención requerido y cambia automáticamente según el contexto seleccionado.

> Cuando los filtros están en Todos, el resultado representa el total del periodo. Un indicador rojo significa incumplimiento de la meta y no un error del informe.

---

## 8. Validación de indicadores

### Qué hacer

1. Abrir **Validación de indicadores**.
2. Señalar la tabla superior con los tres resultados.
3. Señalar la tabla inferior con numeradores y denominadores.
4. Relacionar un resultado con sus valores de comprobación.

### Qué decir

> Esta página aporta trazabilidad. La tabla superior presenta los indicadores y la inferior muestra los datos utilizados para verificarlos manualmente.

> Por ejemplo, 1.069 lotes vencidos divididos entre 7.782 lotes despachados producen aproximadamente 13,74 %.

> Esto permite reproducir y comprobar los principales resultados del tablero.

---

## 9. Modelo y pruebas técnicas

### Qué hacer

1. Abrir **Modelo y pruebas técnicas** o la vista de modelo.
2. Señalar las dimensiones de fecha y centro.
3. Señalar las tablas de inventario, telemetría, productos y flota.
4. Señalar las relaciones de uno a varios.
5. No recorrer todas las columnas; explicar solamente la estructura general.

### Qué decir

> El modelo integra inventario, telemetría, productos, flota, centros y fechas. Las dimensiones filtran las tablas operativas mediante relaciones controladas.

> Esta estructura permite analizar los mismos indicadores por periodo, centro, categoría logística y tipo de camión sin duplicar los cálculos.

---

## 10. Cierre

### Qué hacer

1. Volver a **Resumen ejecutivo**.
2. Dejar los filtros en **Todos**.
3. Señalar nuevamente la tarjeta **30 días** y la decisión solicitada.

### Qué decir

> La recomendación principal es aprobar un piloto de rotación para refrigerados con alerta desde el día 30, aplicación de FEFO y bloqueo del despacho vencido.

> Para los transportes de frío proponemos probar la regla combinada, midiendo alertas atendidas y falsas alertas.

> El resultado económico real deberá medirse mediante los lotes efectivamente salvados durante el piloto.

---

## 11. Respuestas para posibles preguntas

### ¿Los Bs 58,94 millones son ahorro?

> No. Representan el valor histórico despachado vencido a costo. El ahorro real debe medirse durante el piloto mediante lotes efectivamente salvados.

### ¿Por qué se propone una alerta desde el día 30?

> Porque crea una ventana aproximada de 15 días antes de alcanzar los 45 días de permanencia asociados al vencimiento de los refrigerados.

### ¿Qué ocurre si la alerta se genera antes?

> Se dispone de más tiempo para actuar, pero aumenta la cantidad de lotes que el equipo debe revisar.

### ¿Qué ocurre si la alerta se genera más tarde?

> Disminuye la carga de alertas, pero también disminuye el tiempo disponible para aplicar FEFO o evitar un despacho vencido.

### ¿Por qué algunos indicadores no cambian en el escenario?

> Porque describen hechos históricos o porque los lotes vencidos continúan siendo detectados dentro del rango evaluado. El indicador más sensible al parámetro es la cantidad de lotes que activan la alerta.

### ¿El escenario garantiza que todos los lotes identificados se salvarán?

> No. Es una simulación histórica que supone una intervención efectiva. Los lotes realmente salvados deben medirse durante el piloto.

### ¿Por qué la merma no se atribuye a la temperatura?

> Porque fue prácticamente igual con desviación térmica, 7,57 %, y sin desviación, 7,59 %. Los datos no muestran una relación económica comprobable.

### ¿Qué regla térmica se recomienda?

> La regla combinada para un piloto, porque eleva la cobertura a 91,3 %, aunque debe controlarse su mayor cantidad de falsas alertas.

### ¿Qué significan los colores del tablero?

> Verde significa que el indicador cumple la meta, ámbar que requiere seguimiento y rojo que necesita intervención. Los colores cambian automáticamente según los filtros y resultados.

### ¿Por qué el resultado global aparece en rojo?

> Porque el resultado total supera el límite crítico definido. El rojo representa incumplimiento de la meta, no un error en los datos ni en Power BI.

### ¿Qué diferencia existe entre los 154 y los 121 casos FEFO?

> Los 154 son todos los incumplimientos FEFO. Los 121 son el subconjunto de lotes vencidos que pudieron haberse priorizado antes. No deben sumarse entre sí.

---

## 12. Orden resumido para memorizar

1. Resumen ejecutivo.
2. Escenario What-if de rotación.
3. Alertas de temperatura.
4. Evidencia FEFO.
5. Control operativo y colores dinámicos.
6. Validación de indicadores.
7. Modelo y pruebas técnicas.
8. Regreso al resumen y cierre.
