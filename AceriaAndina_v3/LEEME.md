# Acería Andina v3 — datos de práctica del Módulo 4

Acería Andina S.A. es una empresa simulada: horno eléctrico, colada continua y dos líneas de laminación (unas 12.000 t de laminado por mes). Todos los datos y nombres son ficticios.

## Cómo empezar

1. Descomprima este archivo en `C:\GIAD`, de modo que quede la carpeta `C:\GIAD\AceriaAndina_v3`. Use esa ruta corta: los proyectos de rescate que se publican en cada sesión esperan encontrar los datos ahí.
2. Abra Power BI Desktop y use **Obtener datos** sobre los archivos de la carpeta `crudo`.
3. Los archivos llegan tal como salen de los sistemas de la planta, **con errores reales a propósito**. Encontrarlos y corregirlos es parte de las prácticas.

Las fechas de `crudo` vienen como texto DD/MM/AAAA (configuración regional es-BO) y los números con punto decimal (en-US).

## Activos y periodo

- 18 activos en el catálogo (COMP-01 a COMP-18). Cuatro tienen registro de producción: COMP-03 / COL-01 Colada Continua 01, COMP-05 / COL-02 Colada Continua 02, COMP-04 / LAM-01 Línea de Laminación 1 y COMP-07 / LAM-02 Línea de Laminación 2.
- Turnos: A 06:00–14:00, B 14:00–22:00, C 22:00–06:00.
- Periodo: 01/01/2025 al 07/10/2026 (octubre 2026 es un mes en curso).

## Archivos de la carpeta crudo

| Archivo | Qué representa cada fila | Sesiones |
| --- | --- | --- |
| produccion/produccion_AAAA_MM.csv | Fecha × turno × activo (22 archivos mensuales) | S01, S03, S05–S08 |
| telemetria_20261006.csv | Una lectura por segundo de LAM-01, turno A del 06/10/2026 | S02–S04 |
| catalogo_activos.xlsx | Un activo | S03–S06 |
| catalogo_activos_S04Lab1_con_tecnico_asignado.xlsx | Un activo, con el técnico asignado (dato personal) | S04, Laboratorio 1 |
| fact_ordenes_silver.csv | Una orden de mantenimiento (2026) | S03–S05, S09 |
| eventos_parada.csv | Un evento de parada de 10 minutos o más | S07–S09 |
| metas_kpi.csv | Año × etapa × indicador, con la meta en % | S08 |
| perfiles_activos_kmeans_v1.csv | Un activo, con su perfil de mantenimiento | S09 |
| fact_costos_scrap.csv | Banda de sensibilidad de scrap | S10 |
| fact_caso_inversion.csv | Un caso de inversión | S10 |
| usuarios_rls.csv | Un usuario del informe (correos ficticios) | S11 |

## Columnas de produccion_AAAA_MM.csv

| Columna | Descripción |
| --- | --- |
| fecha | Fecha del turno, texto DD/MM/AAAA |
| turno / horario_turno | A, B, C y su horario |
| id_activo | Código ERP (COMP-xx); clave hacia el catálogo |
| nombre_activo, area, etapa | Atributos del activo |
| supervisor | Nombre del supervisor del turno (dato personal ficticio) |
| minutos_planificados | Minutos planificados del turno |
| minutos_parada | Minutos detenidos en el turno |
| ciclo_ideal_min_unidad | Minutos por unidad a velocidad ideal |
| unidades_totales / unidades_buenas / unidades_rechazadas | Producción del turno |
| peso_unidad_t | Toneladas por unidad |
| toneladas_buenas | unidades_buenas × peso_unidad_t |

## Columnas de eventos_parada.csv

evento_id, fecha (AAAA-MM-DD), turno, id_activo, categoria (Mecánica, Eléctrica, Proceso, Calidad), senal (causa concreta) y duracion_min.

## Monedas

Las órdenes de mantenimiento están en bolivianos (tarifa_hora_bs, costo_bs); los costos de scrap y de inversión, en dólares. No se mezclan en una misma medida sin conversión explícita.

## Proyectos de rescate

Si en alguna sesión no llega con su propio archivo terminado, en el tema de esa sesión en Classroom encontrará un **AceriaAndina_v3_Rescate_SXX.zip**. Descomprímalo también en `C:\GIAD` (se agrega a la misma carpeta `AceriaAndina_v3`), abra el `.pbip` y pulse **Actualizar**. Si su carpeta está en otra ruta, cambie el parámetro en **Transformar datos → Editar parámetros** (la ruta debe terminar en barra invertida).
