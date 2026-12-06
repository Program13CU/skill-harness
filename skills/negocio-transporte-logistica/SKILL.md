---
name: negocio-transporte-logistica
description: "Opera y monta un negocio de transporte y logística: paquetería y última milla, carga completa, grupaje, mudanzas, frío, almacén y distribución, flota propia o subcontratada. Calcula el coste real por kilómetro y por entrega (combustible, mantenimiento, neumáticos, seguros, amortización, peajes, conductor y kilómetros en vacío), dimensiona la flota, planifica rutas y ventanas horarias, organiza el almacén y fija el precio mínimo rentable. Úsala cuando pidan 'monto una empresa de transporte', 'cuánto cuesta repartir un paquete', 'qué tarifa pongo por kilómetro', 'cuántas furgonetas necesito', 'me conviene una flota eléctrica' o 'quiero ser subcontratista de última milla'."
category: negocios-sectoriales
tags: ["transporte", "logistica", "ultima-milla", "flota", "almacen", "rutas", "coste-por-kilometro", "paqueteria"]
---

# Negocio de transporte y logística

## Cuándo usar

- Hay que decidir si se abre, se compra o se escala una empresa de transporte, paquetería, almacén o reparto urbano.
- Piden el coste real por kilómetro o por entrega, o la tarifa mínima que no destruye margen.
- Hay que dimensionar flota (cuántos vehículos, paradas por jornada, ocupación) y decidir entre flota propia y subcontratación, o entre diésel y eléctrico.
- Hay que montar rutas, ventanas horarias, almacén, picking o una red de última milla.

Si lo que piden es el estudio financiero completo (inversión, VAN, TIR, escenarios), pásalo por **estudios-factibilidad-inversiones**; esta skill aporta el oficio y las cifras del sector.

## Formatos y su economía

| Formato | Inversión de entrada | Margen bruto típico (1) | Barrera principal | Riesgo principal |
|---|---|---|---|---|
| Paquetería y última milla | furgoneta 12.000-28.000; moto o bici 1.500-6.000 | 15-30 % | densidad de entregas en la zona | tarifa por paquete a la baja |
| Carga completa | tractora con semirremolque 60.000-160.000 | 8-15 % | autorización y cliente industrial | kilómetros en vacío y carburante |
| Grupaje | muelles, nave y flota mixta | 12-20 % | red de delegaciones | daños por manipulación |
| Mudanzas | camión, montadores y embalaje | 20-35 % | equipo humano y reputación | siniestros y reclamaciones |
| Frigorífico | vehículo isotermo 45.000-110.000, certificación | 10-18 % | cadena de frío certificada | rotura de frío y penalizaciones |
| Almacén y distribución | 60-250 por m2 según estanterías y altura | 15-25 % | ubicación y contratos | coste fijo con la nave medio vacía |
| Flota propia industrial | activos altos y taller | 5-12 % | contratos a 3-5 años | inmovilizado y ocio de flota |
| Subcontratación de conductores | casi sin activos | 5-12 % del contrato | red fiable de conductores | rotación y sanciones |
| Reparto urbano en moto o bici | 1.500-6.000 por unidad | 20-40 % en zona densa | acceso a zonas restringidas | clima y siniestralidad |

(1) Sobre facturación y antes de estructura. Varía por país, precio del carburante y convenio: valida con tus propios albaranes.

## Coste por kilómetro y por entrega

Coste total = fijos + variables. Los fijos (seguro, impuestos, amortización, estacionamiento, estructura) corren aunque el vehículo esté parado. Reparte por **kilómetro realmente recorrido**, no solo por el cargado.

| Partida | Base de cálculo | Referencia en furgoneta de 3,5 t diésel |
|---|---|---|
| Combustible o energía | litros/100 km x precio | 8-11 l/100 km → 0,10-0,18 por km |
| Mantenimiento | plan por kilómetros | 0,03-0,06 por km |
| Neumáticos | juego cada 40.000-60.000 km | 0,015-0,03 por km |
| Seguro, impuestos y tasas | primas y anual dividido por km previstos | 0,03-0,08 por km |
| Amortización | (precio - valor residual) / km de vida útil | 0,06-0,12 por km |
| Peajes y estacionamiento | facturas reales | puede duplicar el coste urbano |
| Conductor | coste de empresa por hora x horas | 18-30 por hora |
| Dietas y pernoctas | noches fuera | 30-80 por noche, según país |
| Estructura | oficina, software, gestoría | 5-12 % del coste directo |

Ejemplo: furgoneta con 45.000 km al año, 200 días de reparto, 60 km al día y 22 entregas diarias.

| Concepto | Cálculo | Importe al día |
|---|---|---|
| Variable por km | 0,28 por km x 60 km | 16,80 |
| Conductor | 8 h x 19 | 152,00 |
| Fijos repartidos | 9.000 al año / 200 días | 45,00 |
| **Total** | | **213,80** |
| Coste por entrega | 213,80 / 22 | 9,72 |
| Precio mínimo rentable | coste / (1 - margen del 18 %) | 11,85 por entrega |

Un 15-25 % de los kilómetros va en vacío (reposicionamiento y retorno): cobras los cargados y pagas los vacíos, así que mételo en el denominador. El coste por entrega baja subiendo entregas por hora y densidad, no recortando el coste del conductor.

## Dimensionado de flota

```
Paradas por jornada = horas utiles de reparto x paradas por hora
Vehiculos = entregas diarias / (paradas por jornada x ocupacion objetivo)
```

- Paradas por hora reales: 8-12 en urbano denso con furgoneta, 15-25 en moto o bici, 4-7 en polígono o rural; y de 6 a 8 horas útiles dentro de una jornada de 9-10 h (carga, descansos, tráfico).
- Ocupación objetivo del 80-90 % de la capacidad, con colchón para picos y recogidas: furgoneta mediana 60-120 paquetes pequeños u 8-12 palés, moto 20-40 paquetes.
- **Un vehículo más deja de mejorar el margen** cuando su ruta no llena la jornada: por debajo del 60-70 % de capacidad solo añades coste fijo.
- Eléctrico contra diésel: compensa con mucho kilómetro urbano y paradas frecuentes (menos consumo y mantenimiento, acceso a zonas restringidas). Con 15.000-25.000 km al año y carga en nave propia la diferencia por km se estrecha; con pocos kilómetros la inversión extra no se recupera. Comprueba precio de la energía, autonomía real en invierno y vida de la batería.

## Rutas, ventanas y prueba de entrega

- Secuencia por proximidad, no por orden de pedido (una ruta mal ordenada pierde 30-60 minutos al día) y reagrupa por zonas y franjas: comercio y empresa de mañana, domicilio de tarde, cuando hay alguien.
- Cada ventana horaria estrecha recorta un 20-40 % las paradas por hora: se cobra o se rechaza. La prueba de entrega es firma, foto y geolocalización, porque sin prueba cada reclamación se paga.
- **Devoluciones y reintentos son el coste oculto**: un reintento cuesta 0,6-1,2 veces la entrega original. Mide la entrega a la primera y cóbrala cuando el fallo es del cliente.
- Puntos de recogida y taquillas eliminan el intento fallido y son la palanca más barata de la última milla.

## Almacén

| Concepto | Referencia |
|---|---|
| Posición de palé | base 1,2 x 1,0 m; 1,5-2,5 m2 por posición con pasillos |
| Altura útil de estantería | 6-9 m en nave nueva, 4-6 m en nave antigua |
| Densidad de huecos | 60-120 por cada 1.000 m2 según pasillos y altura |
| Muelles | 1 muelle por cada 8-15 camiones diarios, 6-8 m de ancho |
| Picking manual | 60-120 líneas por hora o 100-200 unidades por hora |
| Exactitud de inventario | objetivo por encima del 99,5 %; por debajo se vende lo que no hay |

Embalaje y etiquetado se calculan por unidad enviada (0,05-0,40 según tamaño, más etiqueta y precinto). Cada error de picking cuesta devolución, reintento y llamada: 15-40 por incidencia, sin contar la reputación.

## Última milla

- El coste por paquete lo manda la **densidad**: 5 entregas por km2 al día es ruina; 50 en la misma zona cambia el precio. Referencia honesta: 2-5 por paquete en zona densa y madura, 6-12 en zona dispersa con ventanas; la tarifa que paga el comercio suele ser menor y la diferencia la cubre el volumen o el subcontratista.
- Puntos de recogida y taquillas agrupan 20-200 paquetes y bajan el tramo final a la mitad o menos.
- Subcontratista: cobra por paquete o por ruta y pone vehículo y carburante. Su margen real es del 5-15 % y vive de la densidad; si le aprietas el precio, abandona y te deja la ruta muerta.

## Subcontratación, seguros y cumplimiento

| Decisión | Cuándo elegirla | Qué vigilar |
|---|---|---|
| Conductor autónomo | picos, rutas sueltas, arranque sin activos | falso autónomo y exclusividad |
| Plantilla propia | ruta estable todo el año | coste fijo y convenio |
| Flota propia | contratos a 3-5 años que llenan la jornada | inmovilizado y ocio de flota |
| Flota subcontratada | demanda volátil o zonas nuevas | dependencia de un solo proveedor |

- Seguro de mercancía con franquicia y límite por kilo: comprueba qué excluye (frágil, perecedero, electrónica, joyas). Los límites de indemnización por pérdida o retraso dependen del país y del convenio internacional: confírmalos con tu aseguradora antes de firmar contratos industriales.
- Estructura: 1 jefe de tráfico por cada 15-30 vehículos, 1 administrativo por cada 20-40, 1 mecánico por cada 20-40 si hay taller.
- Autorizaciones de transporte (pública, privada, complementaria) con sus requisitos de vehículo, antigüedad y capacitación profesional, y tacógrafo con tiempos de conducción y descanso desde cierto peso: una sola sanción se come el margen de la semana. Cambian por país.
- Masas y dimensiones por eje y totales, ADR si aplica, ITV al día y permisos municipales de carga y descarga con sus horarios y zonas restringidas.

## Mantenimiento, disponibilidad y KPIs

- Plan preventivo por kilómetros (aceite, filtros, frenos, correas, neumáticos, batería) antes que correctivo, y en valle mejor que en campaña; taller propio a partir de 20-30 vehículos y, por debajo, taller externo con contrato de prioridad.
- **Vehículo parado es ingreso perdido**: 2 días de avería en una ruta de 400 al día son 800 de facturación, más el vehículo de sustitución.
- Vigila presión de neumáticos y conducción: 0,5 bar de menos se nota un 2-4 % en consumo.

| Indicador | Referencia sana |
|---|---|
| Coste por entrega | conocido y desglosado, no estimado |
| Entregas por hora | 8-12 urbano denso, 15-25 moto o bici |
| Ocupación de flota | 80-90 % |
| Kilómetros en vacío | por debajo del 20 % |
| Entregas a la primera | por encima del 92 % |
| Siniestralidad | siniestros por millón de km, a la baja |
| Rotación de almacén | según producto; lo que no rota ocupa hueco gratis |

## Errores típicos

- Calcular la tarifa solo con el carburante: deja fuera conductor, amortización, seguro y vacíos.
- Vender por debajo del coste por kilómetro para «entrar en el cliente» y quedarse dentro un año.
- No contar los reintentos ni las devoluciones: el margen se evapora en la segunda visita.
- Comprar flota antes de tener contratos firmados: activo caro con jornada a medias.
- Cobrar por kilómetro cargado ignorando que el retorno también se paga.
- Ignorar el tacógrafo y los tiempos de descanso hasta que llega la sanción.
- Subcontratar al precio más bajo y perder la ruta cuando el subcontratista quiebra.
- Almacén lleno de producto que no rota: huecos pagados y picking más lento.
- Seguro de mercancía con límite por kilo inferior al valor de la carga transportada.
- Comprar eléctrico sin comprobar autonomía real, carga y acceso a la zona de reparto.

## Checklist antes de entregar

1. ¿Está el coste por kilómetro desglosado por partida, con fijos y variables separados?
2. ¿Está el coste por entrega calculado con entregas reales por jornada?
3. ¿El precio mínimo rentable sale del coste, no del precio de la competencia?
4. ¿Los kilómetros en vacío están medidos e incluidos?
5. ¿El dimensionado de flota parte de paradas por hora verificadas?
6. ¿Se ha comprobado la ocupación y se sabe cuándo un vehículo más no aporta?
7. ¿Diésel o eléctrico se ha decidido con kilómetros anuales y coste de energía reales?
8. ¿Las devoluciones y reintentos tienen coste asignado y se miden?
9. ¿Almacén, picking y exactitud de inventario están presupuestados por unidad?
10. ¿Seguros, límites de indemnización y licencias están comprobados y por escrito?
11. ¿Los KPIs se miden con datos propios y no con estimaciones?

## Continuar el trabajo

- Estudio económico completo del proyecto: **estudios-factibilidad-inversiones**.
- Costes del país, salarios y entorno: **economia-negocios-erp**.
- Compras de vehículos, equipos y consumibles: **compras-tiendas-online**.
- Obra, nave o reforma de almacén: **negocio-construccion**.
- Fabricación de piezas o producto transportado: **negocio-manufactura**.
- Sistema de gestión, rutas y datos: **construir-erp**.
