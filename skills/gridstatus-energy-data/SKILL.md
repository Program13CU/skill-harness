---
name: gridstatus-energy-data
description: "Consulta datos eléctricos de los operadores de red de EE. UU. con la API de GridStatus.io: carga del sistema, precios LMP, mix de generación y servicios auxiliares, en tiempo real y en histórico. Úsala cuando pidan 'precios de electricidad', 'datos de ERCOT', 'LMP de CAISO', 'mix de generación', 'carga del sistema' o cualquier consulta de datos de un ISO."
category: energia
tags: ["energia", "datos", "api", "iso", "precios", "python", "red-electrica"]
---

# Datos de red eléctrica con GridStatus

Acceso a los mercados eléctricos de EE. UU. a través de la API de GridStatus.io: carga, precios (LMP), generación, mix de combustible y más, tanto en tiempo real como en histórico.

## Cuándo usar
- Hay que obtener precios de electricidad, carga o mix de generación de un ISO.
- Se analiza el comportamiento de la red en una zona o un nodo concretos.
- Se prepara un informe con datos reales de mercado, no con cifras de ejemplo.
- Se depura una consulta que devuelve datos vacíos, viejos o con error de autenticación.

Para estudios de interconexión o flujo de potencia usa `der-hosting-capacity-mitigation` o `egret-power-optimization`. Para auditoría de consumo en instalaciones, `energy-auditor`.

## Por qué el SDK y no curl
Usa siempre el SDK de Python. La API HTTP directa tiene un fallo crítico en el plan gratuito: **ignora los parámetros de fecha** y devuelve datos de muestra de hace años. El SDK trata bien todos los parámetros y devuelve datos actuales; curl solo sirve para endpoints que no son de consulta, como los metadatos de un dataset.

## Puesta en marcha
1. Instala el SDK en un entorno aislado con `uv`:

```bash
cd /tmp && uv venv -q && source .venv/bin/activate && uv pip install gridstatusio pandas -q
```

2. Consigue la clave. Busca `GRIDSTATUS_API_KEY` en el fichero `.env` del usuario; si no está, indícale que cree la cuenta en https://www.gridstatus.io, saque la clave desde la página de ajustes y añada la línea `GRIDSTATUS_API_KEY=...` al `.env`.

3. Consulta. Plan gratuito: **500.000 filas al mes**; usa siempre el parámetro `limit`.

```python
import os
os.environ['GRIDSTATUS_API_KEY'] = 'clave_del_dotenv'

from gridstatusio import GridStatusClient
client = GridStatusClient()

df = client.get_dataset(
    dataset="isone_fuel_mix",
    start="2026-01-25",
    end="2026-01-26",
    limit=100
)
```

## ISOs soportados
| ISO | Región | Datasets clave |
| --- | --- | --- |
| ERCOT | Texas | `ercot_load`, `ercot_spp_*`, `ercot_fuel_mix` |
| CAISO | California | `caiso_load`, `caiso_lmp_*`, `caiso_fuel_mix` |
| PJM | Atlántico medio y Medio Oeste | `pjm_load`, `pjm_lmp_*`, `pjm_standardized_*` |
| MISO | Medio Oeste | `miso_load`, `miso_lmp_*` |
| NYISO | Nueva York | `nyiso_load`, `nyiso_lmp_*` |
| ISO-NE | Nueva Inglaterra | `isone_load`, `isone_lmp_*`, `isone_fuel_mix` |
| SPP | Suroeste y centro | `spp_load`, `spp_lmp_*` |

Convención de nombres: `{iso}_{tipo_de_dato}_{frecuencia}`.

- `ercot_load`: carga del sistema ERCOT.
- `caiso_lmp_real_time_5_min`: LMP de CAISO en tiempo real cada 5 minutos.
- `pjm_lmp_day_ahead_hourly`: LMP horario del día anterior en PJM.

## Patrones frecuentes
Todas las consultas siguen la misma forma: `client.get_dataset(dataset=..., start=..., end=..., limit=...)`. Para volcados largos, ejecuta el script en un heredoc de Python con el entorno ya activado.

Mix de generación actual:

```python
latest = df.iloc[-1]
total = latest[['coal','hydro','natural_gas','nuclear','oil','solar','wind','wood','refuse','other']].sum()
print(f"Oil: {latest['oil']:.0f} MW ({latest['oil']/total*100:.1f}%)")
```

Carga del sistema con zona horaria del mercado:

```python
df = client.get_dataset(dataset="pjm_load", start="2026-01-25", end="2026-01-26",
                        timezone="US/Eastern", limit=100)
print(f"Current load: {df.iloc[-1]['load']:,.0f} MW")
```

Precio por nodo, filtrando por columna:

```python
df = client.get_dataset(dataset="ercot_spp_real_time_15_min", start="2026-01-25",
                        end="2026-01-26", filter_column="location",
                        filter_value="HB_HOUSTON", limit=100)
print(f"Houston price: ${df.iloc[-1]['spp']:.2f}/MWh")
```

Carga por zona con datasets estandarizados (`df['load.comed']`, `df['load.aep']`): la zona llega como columna después de la consulta, así que no se filtra por ella sino que se lee del DataFrame.

## Potencia y energía
La carga en MW es potencia instantánea. La energía en MWh es potencia por tiempo.

| Frecuencia | Fórmula | Ejemplo |
| --- | --- | --- |
| 5 minutos | `energia_MWh = carga_MW * (5/60)` | 100.000 MW x 0,0833 = 8.333 MWh |
| 15 minutos | `energia_MWh = carga_MW * (15/60)` | 100.000 MW x 0,25 = 25.000 MWh |
| Horaria | `energia_MWh = carga_MW * 1` | 100.000 MW x 1 = 100.000 MWh |

En pandas, la energía de un periodo se obtiene multiplicando la columna de carga por la fracción de hora antes de sumar: `(df['load'] * (5/60)).sum()`; divide entre 1000 para pasar a GWh.

## Parámetros y descubrimiento de datasets
| Parámetro | Tipo | Descripción |
| --- | --- | --- |
| `dataset` | str | Obligatorio. Identificador del dataset |
| `start` / `end` | str | Rango de fechas (AAAA-MM-DD o ISO) |
| `limit` | int | Máximo de filas devueltas |
| `timezone` | str | `"market"` para hora local del ISO, o `"US/Central"`, etc. |
| `filter_column` | str | Columna por la que filtrar |
| `filter_value` | str o lista | Valor o valores a igualar |
| `filter_operator` | str | `=`, `!=`, `>`, `<`, `>=`, `<=`, `in` |
| `resample` | str | Frecuencia de agregación (`"1 hour"`, `"1 day"`) |
| `resample_function` | str | `mean`, `sum`, `min`, `max` |

Antes de consultar un rango dudoso, mira los metadatos del dataset (y recuerda que `client.list_datasets(filter_term="fuel_mix", return_list=True)` lista los disponibles):

```python
import requests
api_key = os.environ.get('GRIDSTATUS_API_KEY')
meta = requests.get("https://api.gridstatus.io/v1/datasets/pjm_load",
                    headers={"x-api-key": api_key}).json()
print(meta['earliest_available_time_utc'], meta['latest_available_time_utc'])
```

## Diagnóstico de fallos
| Síntoma | Causa | Solución |
| --- | --- | --- |
| Datos viejos o de ejemplo | Se usó curl en lugar del SDK | Cambia al SDK de Python |
| 401 Unauthorized | Clave ausente o incorrecta | Revisa `GRIDSTATUS_API_KEY` |
| DataFrame vacío | Rango fuera de cobertura | Comprueba los metadatos del dataset |
| ModuleNotFoundError | SDK no instalado | Repite la instalación con `uv` |
| "Unknown column" al filtrar por zona | La zona es columna, no filtro | Lee `df['load.comed']` |
| 429 Rate Limited | Demasiadas peticiones | El SDK reintenta con retroceso |

## Errores típicos
- Consultar con curl y dar por buenos datos de hace años.
- Omitir `limit` y gastar la cuota mensual en una sola consulta.
- Filtrar por una columna de zona que aún no existe en el DataFrame.
- Asumir que un rango de fechas está cubierto sin mirar los metadatos.
- Mezclar zonas horarias y comparar horas que no coinciden.
- Sumar MW como si fueran MWh sin multiplicar por el intervalo.
- Tratar el mix de generación como porcentaje cuando viene en MW.
- Poner la clave de API en el propio script en lugar del `.env`.
- Ignorar el reintento con retroceso ante un 429 y martillear la API.
- Reutilizar un DataFrame de otro ISO cambiando solo el nombre del dataset.

## Checklist antes de entregar
1. ¿La consulta se hizo con el SDK de Python y no con curl?
2. ¿`GRIDSTATUS_API_KEY` viene del entorno y no del código?
3. ¿Todas las consultas llevan `limit`?
4. ¿El rango de fechas está dentro de la cobertura del dataset?
5. ¿Se eligió el dataset correcto para el ISO pedido?
6. ¿La zona horaria es la del mercado o la del usuario, según el caso?
7. ¿Los MW se convirtieron a MWh con el intervalo correcto?
8. ¿Los filtros usan columnas que existen antes del filtrado?
9. ¿Se verificó el resultado (número de filas, última marca temporal)?
10. ¿Se documentó de qué ISO y dataset sale cada cifra?

## Continuar el trabajo
- `egret-power-optimization`: para pasar de los datos de mercado a la optimización del despacho.
- `der-hosting-capacity-mitigation`: si el análisis es de interconexión de generación o almacenamiento.
- `energy-auditor`: cuando el consumo a analizar es de una instalación y no de un mercado.
- `dashboard-builder`: para publicar series de precio o carga en un panel.
- `data-quality`: para validar huecos y valores atípicos antes de concluir nada.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `gridstatus-energy-data` del repositorio
**misterclean/claude-plugins** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/misterclean/claude-plugins/HEAD/skills/gridstatus-api/SKILL.md
