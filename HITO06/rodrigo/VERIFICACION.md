# Verificacion de fuentes de Rodrigo S06

Comprobaciones directas de los CSV disponibles; no equivalen a una actualizacion de Power BI.

| Control | Resultado | Esperado | Estado |
|---|---:|---:|---|
| Productos claves vacias | 0 | 0 | OK |
| Productos claves duplicadas | 0 | 0 | OK |
| Flota claves vacias | 0 | 0 | OK |
| Flota claves duplicadas | 0 | 0 | OK |
| Inventario claves vacias | 0 | 0 | OK |
| Inventario claves duplicadas | 0 | 0 | OK |
| Centros | 6 | 6 | OK |
| IoT sin producto | 0 | 0 | OK |
| IoT sin camion | 0 | 0 | OK |
| Inventario sin producto | 0 | 0 | OK |
| Viajes con order_id inconsistente o vacio | 0 | 0 | OK |
| Viajes con camion_id inconsistente o vacio | 0 | 0 | OK |
| Viajes con producto_id inconsistente o vacio | 0 | 0 | OK |
| Diferencia lecturas validas y agrupadas | 0 | 0 | OK |

- Lecturas de origen: 191710.
- Lecturas excluidas por la regla existente: 0.
- Viajes validos consolidados: 8000.

Las matrices estan preparadas para probar filtros por centro, producto, camion y mes. Deben ejecutarse en Power BI. El control global de diferencia de lecturas debe ser cero. El conteo de lecturas invalidas informa exclusiones y no necesariamente debe ser cero.

El consolidado asigna cada viaje a su fecha de inicio; la telemetria usa la fecha de cada lectura. Por ello, los conteos por mes no deben conciliarse directamente entre ambas tablas.