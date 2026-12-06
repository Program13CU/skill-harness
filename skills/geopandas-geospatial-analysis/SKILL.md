---
name: geopandas-geospatial-analysis
description: "Analiza datos vectoriales geoespaciales en Python con GeoPandas 1.2: entorno reproducible con versiones fijadas, CRS y reproyección, validez geométrica, uniones espaciales, exportación a GeoPackage o GeoParquet y privacidad de coordenadas sensibles. Actívala con 'cruza estos puntos con las zonas', 'calcula áreas por distrito', 'reproyecta esta capa' o 'audita este GeoPackage', y siempre antes de publicar mapas o datos derivados."
category: datos
tags: ["geopandas", "gis", "vectorial", "crs", "geoparquet", "privacidad", "python", "shapely"]
---

# Análisis geoespacial con GeoPandas

GeoPandas trabaja datos vectoriales planares como `GeoSeries` y `GeoDataFrame`. Esta skill fija el objetivo en **GeoPandas 1.2.0** (publicada el 2026-09-28); el comportamiento descrito se verificó contra esa versión.

## Cuándo usar
- Auditar una capa vectorial local (GeoPackage, Shapefile, GeoParquet, WFS descargado).
- Elegir y justificar un CRS antes de medir áreas, distancias, buffers o vecinos.
- Diagnosticar geometrías nulas, vacías, inválidas o colapsadas y planificar su reparación.
- Cruzar capas con `sjoin`, `sjoin_nearest`, `overlay`, `clip` o `dissolve` con reglas explícitas.
- Exportar resultados con contrato de esquema, CRS y recuento verificados.
- Publicar mapas o datos derivados sin filtrar coordenadas exactas.

Si el encargo es ráster o teledetección, no es esta skill. Para limpieza tabular sin geometría, usa **data-quality**; para cargar el resultado en una base de datos relacional, **bases-de-datos**.

## Entorno reproducible
GeoPandas 1.2.0 exige Python 3.11+, NumPy >= 2, pandas >= 2.2, Shapely >= 2.1, pyproj >= 3.7, pyogrio >= 0.8 y `packaging`. El wheel de pyproj actual requiere Python 3.12+.

```bash
uv venv --python 3.12
uv pip install \
  "geopandas==1.2.0" \
  "numpy==2.5.3" \
  "pandas==3.0.6" \
  "shapely==2.1.2" \
  "pyproj==3.8.0" \
  "pyogrio==0.13.0" \
  "pyarrow==25.0.1" \
  "packaging==26.3"
```

- Fija también los paquetes opcionales de plotting y de PostGIS en el lock del proyecto.
- No mezcles paquetes geoespaciales binarios de canales incompatibles.

## Flujo de trabajo
Los ayudantes locales son deterministas, rechazan rutas de red y de archivo comprimido, acotan bytes y número de features y emiten JSON sin coordenadas ni identificadores.

| CLI | Para qué sirve |
|---|---|
| `scripts/vector_inventory.py` | Inventario técnico redactado de una capa local |
| `scripts/crs_reprojection_plan.py` | Unidades, ejes y plan de transformación y antimeridiano |
| `scripts/geometry_validity_report.py` | Auditoría de validez en seco; reparación opcional a un GeoPackage nuevo |
| `scripts/spatial_join_audit.py` | Semántica del predicado, IDs duplicados y cardinalidad |
| `scripts/export_plan.py` | Contrato de exportación que no ejecuta nada |
| `scripts/sensitive_coordinates_checklist.py` | Puerta de privacidad antes de publicar |

1. Inspecciona la capa con `vector_inventory.py` y conserva los hashes de origen.
2. Usa `crs_reprojection_plan.py` para comparar transformaciones candidatas. Solo planifica: ejecuta tú el `to_crs()` o la transformación pyproj aparte.
3. Audita la geometría con `geometry_validity_report.py`; compara los cambios simulados antes de pedir la salida GeoPackage.
4. Ejecuta el análisis con predicados, unidades de CRS, precisión y reglas de agregación explícitos. `spatial_join_audit.py` mide la cardinalidad de la unión; no exporta ni disuelve.
5. Revisa el contrato con `export_plan.py`, luego escribe y reabre el archivo real. Un plan correcto **no** ha escrito nada.
6. Revisa divulgación y generalización antes de compartir datos derivados o mapas.

## Contrato de seguridad y privacidad
- Coordenadas exactas, direcciones, límites de parcela, trayectorias y uniones de área pequeña son datos sensibles. Los informes por defecto dan recuentos, categorías, extensiones gruesas e identificadores redactados.
- Nunca cargues automáticamente una URL, un URI de nube, una ruta GDAL `/vsi*`, un archivo comprimido ni geocodifiques una dirección. Pide aprobación, valida procedencia y hashes y deja el archivo local descomprimido en un espacio aislado.
- Los drivers GDAL/OGR, GEOS, PROJ, pyogrio, Shapely, pyproj y sus wheels son una frontera de código nativo: usa wheels oficiales o conda-forge, registra versiones, restringe drivers y procesa datos no confiables en sandbox.
- No abras archivos de oficina con macros ni archivos anidados mediante drivers GDAL permisivos.
- Lee solo secretos nombrados, como `GEOPANDAS_POSTGIS_PASSWORD`, desde un gestor de secretos o variable de entorno acotada. Nunca incrustes la contraseña en una URL ni imprimas el motor o el entorno.
- Todo artefacto derivado necesita hashes y versiones de origen, CRS, parámetros, predicado, cardinalidad, decisiones de precisión y reparación, y comprobación de recuentos.

## Puertas de corrección
1. **Identidad y procedencia**: capa de origen, clave estable de feature, IDs duplicados, recuento de filas, columna de geometría, driver y hash de contenido.
2. **Estado de la geometría**: cuenta por separado nulas, vacías, inválidas, mixtas, Z/M y colapsadas. `None` es ausente; una geometría Shapely vacía es real.
3. **Semántica del CRS**: exige metadatos de CRS. `set_crs()` asigna metadatos; `to_crs()` transforma coordenadas. Nunca adivines el CRS por el rango de coordenadas.
4. **Unidades y operación**: GeoPandas es planar. Las coordenadas geográficas son angulares: no las uses para buffer, distancia, área, vecinos, rejillas de precisión ni tolerancias. Elige un CRS local o de área equivalente, o un método geodésico.
5. **Calidad de la transformación**: revisa orden de ejes, área de uso, pipeline de datum, exactitud esperada, estado provisional y rejillas ausentes. Deja la red PROJ desactivada salvo aprobación explícita.
6. **Topología y precisión**: valida antes y después de reparar o superponer. Elige la rejilla de precisión a partir de la exactitud de origen y las unidades del CRS; un snapping arbitrario colapsa features o sesga el resultado.
7. **Cardinalidad**: declara si esperas uno a uno, uno a muchos o muchos a muchos antes de `merge`, `sjoin` o `sjoin_nearest`, y audita después filas sin pareja y filas multiplicadas.
8. **Contrato de salida**: ruta nueva, ID de feature estable, esquema, CRS y codificación documentados, reapertura del artefacto y comparación de recuentos y tipos.

## CRS y antimeridiano
GeoPandas guarda el CRS como `pyproj.CRS`. Los arrays usan el orden GIS tradicional `(x, y)`, aunque las definiciones de autoridad pueden declarar ejes con latitud primero. Usa `Transformer(..., always_xy=True)` en pipelines de arrays y registra esa decisión.

`to_crs()` transforma vértices y asume que cada segmento es recto en el CRS de origen; no transforma arcos geodésicos. Las geometrías que cruzan +-180 grados o un límite de proyección se envuelven mal: detecta el cruce, divide y desenvuelve, densifica en una representación geográfica documentada, transforma por partes y valida. No uses Web Mercator como CRS general de medición.

```python
crs = gdf.crs  # un pyproj.CRS cuando existe
if crs is None or crs.is_geographic:
    raise ValueError("Elige un CRS proyectado justificado antes de medir")

unit_names = [axis.unit_name for axis in crs.axis_info]
areas = gdf.geometry.area  # unidades del CRS, no metros cuadrados automaticos
```

## Estructuras, validez y operaciones
- Un `GeoDataFrame` puede tener varias columnas de geometría con su CRS, pero solo `active_geometry_name` alimenta las operaciones a nivel de frame.
- Los métodos binarios de `GeoSeries` son fila a fila y alinean por índice. Usa `align=False` solo si la pareja posicional es intencionada y verificaste longitudes y orden.
- Nombres de columna e IDs de feature duplicados son ambiguos: resuélvelos antes de uniones y exportaciones.
- Usa `is_valid` y las categorías redactadas de `is_valid_reason()` antes de `make_valid(method="linework"|"structure", keep_collapsed=...)`. La reparación puede cambiar tipo o dimensión: conserva el original y compara recuentos, área, tipos, vacíos y partes colapsadas.
- `set_precision(grid_size, mode=...)` usa unidades del CRS y puede eliminar vértices duplicados o colapsar features. `union_all(method="unary", grid_size=...)` es el valor por defecto robusto. Usa `coverage` solo tras probar no solapamiento con `is_valid_coverage()`.
- Las uniones espaciales **ignoran la tercera dimensión**: features a distinta cota pueden emparejar en XY. Para plantas, estratos o fechas de muestreo usa una restricción de atributo compartida y validada (`on_attribute`); la distancia o intersección real en 3D exige un método que modele Z.
- Los predicados de `sjoin` son direccionales: `left.within(right)` no es `left.contains(right)`. `intersects` incluye contacto de borde; `contains` excluye puntos solo en el borde y `covers` los incluye.
- `predicate="dwithin"` exige `distance` en unidades del CRS. `sjoin_nearest` devuelve todos los vecinos equidistantes y **no** implementa `k=`.
- `overlay(..., make_valid=True)` repara la entrada inválida pero puede cambiar tipos; `keep_geom_type=None` descarta otros tipos con aviso. Un desajuste de precisión crea slivers: cuantifícalos en vez de borrarlos en silencio.
- `clip` disuelve la máscara. El recorte rectangular es rápido pero puede ser sucio y omitir una línea colapsada a punto: valida la salida.
- `dissolve` combina `groupby.agg` con `union_all`: elige agregaciones de atributos explícitas y audita claves de grupo nulas.

## E/S, Arrow y PostGIS
GeoPandas 1.x usa pyogrio por defecto. La disponibilidad y semántica de drivers vienen del GDAL instalado, no de GeoPandas. Prefiere GeoPackage local para intercambio general y GeoParquet con WKB para interoperabilidad columnar.

- GeoParquet usa el esquema estable **1.1.0** por defecto en 1.2. Fija `schema_version="1.0.0"` solo para un consumidor antiguo. La codificación GeoArrow nativa exige 1.1.0 y el bbox covering también. El esquema 2.0.0 es opt-in, solo WKB y exige PyArrow >= 21 para escribir.
- Una clave `crs` ausente en GeoParquet significa `OGC:CRS84`; `crs: null` explícito significa desconocido. No los confundas. Reabre y valida toda exportación.
- En PostGIS usa SQL parametrizado y un `Engine`/`Connection` de SQLAlchemy. `if_exists="replace"` es destructivo: por defecto usa `"fail"` y una transacción.

## Migración desde 0.14 o anterior
- GeoPandas 1.0 solo admite Shapely >= 2: se eliminaron PyGEOS, Shapely < 2 y el backend de índice espacial rtree.
- pyogrio sustituyó a Fiona como motor de E/S. Pasa `engine=` explícito y prueba esquema, vacíos, fechas, codificación y anexado.
- Sustituye `sjoin(op=...)` por `predicate=`, `sindex.query_bulk()` por `sindex.query()`, `unary_union` por `union_all()` y `GeometryArray.data` por `to_numpy()` o `np.asarray`.
- Sustituye `read_file(include_fields=...|ignore_fields=...)` por `columns=`. Usa `schema_version=`, no el eliminado `version=` de GeoParquet.
- No uses `geopandas.datasets`, entry points internos `geopandas.io.*`, `axes`/`colormap` de plot ni operadores de conjuntos.
- `explode()` ahora usa `index_parts=False`; una Series con nombre pasada a `set_geometry()` da el nuevo nombre de columna activa; un índice derecho con nombre puede reemplazar `index_right` en la salida de `sjoin`.
- No asignes `.crs` para sobrescribir metadatos ni dependas de `set_geometry(drop=...)`: usa `set_crs()` y renombra o elimina después.
- En 1.2, sustituye `buffer(resolution=...)` por `quad_segs=...`, elimina la opción caducada `use_pygeos` y usa `sample_points(rng=...)` en lugar de `seed=`.
- Revisa estilos y leyendas tras la reescritura de plotting de 1.2. Evita depender de internals de Matplotlib; `plot(tiles=...)` puede descargar imágenes de mapas base.

## Errores típicos
- Medir área o distancia en EPSG:4326: el resultado sale en grados cuadrados y no significa nada.
- Adivinar el CRS por el rango de coordenadas en vez de exigir metadatos.
- Usar `set_crs()` creyendo que reproyecta: solo etiqueta, no mueve un solo vértice.
- Confundir geometría vacía con nula y contarlas juntas en el informe.
- Reparar con `make_valid` sin conservar el original ni comparar tipos y áreas después.
- Ejecutar `sjoin` sin declarar cardinalidad y descubrir filas duplicadas en el informe final.
- Tratar `sjoin_nearest` como si aceptara `k=`: devuelve todos los empates.
- Ignorar el antimeridiano y obtener features envueltas alrededor del mundo.
- Usar Web Mercator para medir superficies o distancias reales.
- Confundir `crs` ausente en GeoParquet (`OGC:CRS84`) con `crs: null` (desconocido).
- Exportar con `if_exists="replace"` en PostGIS por comodidad.
- Publicar un mapa con tooltips que exponen cada atributo y la ubicación exacta.

## Checklist antes de entregar
1. ¿Quedan registrados capa de origen, hash de contenido y versiones de las librerías nativas?
2. ¿Están todas las geometrías clasificadas como válidas, inválidas, vacías, nulas o colapsadas por separado?
3. ¿El CRS está justificado y las mediciones se hicieron en unidades proyectadas o con método geodésico?
4. ¿Quedaron documentados los parámetros de transformación, incluido `always_xy`?
5. ¿Se validó la topología antes y después de reparar o superponer, con rejilla de precisión justificada?
6. ¿Declara cada unión su cardinalidad esperada y se auditaron filas sin pareja y multiplicadas?
7. ¿Se detectaron y trataron los cruces de +-180 grados de forma documentada?
8. ¿El artefacto de salida está en ruta nueva, con ID estable, esquema, CRS y codificación anotados?
9. ¿El archivo exportado se reabrió y sus recuentos y tipos coinciden con el original?
10. ¿Pasaron los datos derivados y los mapas la revisión de divulgación y generalización?
11. ¿El informe evita coordenadas exactas, direcciones e identificadores sin redactar?

## Continuar el trabajo
- **python-profesional**
- **data-quality**
- **bases-de-datos**
- **data-scraper-agent**
- **automatizacion-procesos**

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `geopandas-geospatial-analysis-1` del repositorio
**k-dense-ai/claude-scientific-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/k-dense-ai/claude-scientific-skills/HEAD/skills/geopandas/SKILL.md