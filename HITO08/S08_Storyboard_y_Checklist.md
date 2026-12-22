# Hito S08 Storyboard y checklist

## Usuario y decisión

- **Quién usa la página:** jefatura de Operaciones y equipo de Datos de AndinaLog.
- **Qué decide:** en qué categorías, camiones y centros priorizar controles de cadena de frío, rotación y despacho.
- **Contexto de uso:** revisión operativa diaria de viajes y revisión semanal o mensual de inventario sobre el periodo y los filtros seleccionados.
- **Riesgo de interpretar mal la señal:** confundir el porcentaje de viajes con el porcentaje de lecturas puede sobredimensionar o minimizar la desviación; ignorar el volumen y el contexto puede dirigir controles al centro o producto equivocado.

## Ficha de metas y umbrales

| KPI | Polaridad | Línea base | Meta | Verde | Rojo | Estado inicial | Justificación |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| Viajes con desviación térmica | Menos es mejor | 14,36 % | 10,0 % | ≤ 10,0 % | > 15,0 % | ▲ Amarillo | Objetivo interno de reducción de 4,36 puntos porcentuales frente a Silver v10. |
| Merma | Menos es mejor | 7,36 % | 5,0 % | ≤ 5,0 % | > 8,0 % | ▲ Amarillo | Objetivo interno de reducción de 2,36 puntos porcentuales y priorización de centros/categorías con mayor pérdida. |
| Lotes salidos vencidos | Menos es mejor | 1.069 | 800 | ≤ 800 | > 1.100 | ▲ Amarillo | Objetivo interno de reducción aproximada del 25 % frente a Silver v10. |

Las tres metas son propuestas operativas internas para S08. La gerencia deberá confirmarlas o ajustarlas durante el POA del Módulo 5.

## Storyboard de tres escenas

### Escena 1 Estado y brecha

- **Pregunta:** ¿cuál de los tres KPI está fuera de meta y cuánto falta para llegar al objetivo?
- **Visual:** tres tarjetas, cada una con valor observado, meta, brecha y estado con texto y símbolo.
- **Transición:** al cambiar año, centro, categoría o tipo de camión se recalculan las tarjetas.
- **Criterio de aceptación:** los valores sin filtros coinciden con S07; el porcentaje se titula explícitamente como porcentaje de viajes; verde, amarillo y rojo respetan los umbrales de la ficha.

### Escena 2 Localización

- **Pregunta:** ¿en qué categoría, tipo de camión o centro se concentra el problema?
- **Visual:** barras de porcentaje de viajes con desviación por tipo de camión, barras de merma por centro y tendencia mensual del porcentaje de viajes.
- **Transición:** seleccionar una barra filtra o resalta los demás visuales y conduce al detalle.
- **Criterio de aceptación:** los ejes indican variable y unidad; las categorías se ordenan de mayor a menor riesgo y los filtros mantienen contexto visible.

### Escena 3 Evidencia

- **Pregunta:** ¿qué movimientos y lotes explican la señal observada?
- **Visual:** tabla con movimiento, lote, producto, centro, fecha de salida y cantidad de merma.
- **Transición:** la selección de centro o categoría reduce la tabla a los registros relacionados.
- **Criterio de aceptación:** cada fila permite identificar el caso operativo que debe revisarse y conserva los filtros aplicados.

## Distribución de la página

1. **Cabecera:** año, centro de distribución, categoría logística y tipo de camión.
2. **Estado:** tarjetas de viajes con desviación, merma y lotes vencidos, más el estado general.
3. **Análisis:** comparación por tipo de camión, comparación por centro y tendencia mensual.
4. **Detalle:** tabla de evidencia para investigar movimientos y lotes.

## Checklist de accesibilidad

| Prueba | Resultado | Evidencia o pendiente | Responsable |
| --- | --- | --- | --- |
| Contraste mínimo 4,5:1 | Pasa en la configuración del proyecto | Texto oscuro y colores de estado heredados de la práctica S08. Confirmar visualmente al abrir Power BI Desktop. | Operador de Power BI |
| Color acompañado de texto y símbolo | Pasa | Estados `✓ Verde`, `▲ Amarillo` y `✕ Rojo`. | Equipo de Datos |
| Orden de tabulación | Pasa estructuralmente | Segmentadores primero, tarjetas después, análisis y detalle al final. Confirmar con Tab en Power BI Desktop. | Operador de Power BI |
| Texto alternativo | Pasa | Las cuatro tarjetas incluyen descripción de KPI, unidad, meta y umbrales. | Equipo de Datos |
| Lectura en escala de grises | Pasa por diseño | El estado no depende solo del color; siempre aparece texto y símbolo. | Equipo de Datos |
| Títulos con unidad, variable y periodo | Pasa en medidas y campos | El indicador principal declara que el porcentaje corresponde a viajes. El periodo responde al filtro de año/mes. | Equipo de Datos |
| Color frente a estado de la ficha | Pasa con la línea base | Los tres KPI se clasifican inicialmente como Amarillo. | Equipo de Datos |

## Comprobaciones al abrir el PBIP

1. Actualizar el modelo si Power BI solicita acceso a la ruta Silver.
2. Confirmar los valores sin filtros: 14,36 %, 7,36 % y 1.069.
3. Probar los cuatro segmentadores y verificar que no cambien el significado de la unidad de análisis.
4. Recorrer la página con Tab y revisar el texto alternativo.
5. Tomar la captura final en vista Ajustar a la página para la entrega en Classroom.
