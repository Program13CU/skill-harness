---
name: electricidad-instalaciones
description: "Diseña, dimensiona y diagnostica instalaciones eléctricas de baja tensión: previsión de cargas, sección de conductores por ampacidad y caída de tensión, protecciones y selectividad, puesta a tierra, motores, cuadros eléctricos y búsqueda de averías. Úsala cuando pidas 'calcula la sección del cable para 30 metros y 16 A', 'qué diferencial pongo en el baño', 'por qué salta el automático de la cocina', 'revisa este cuadro eléctrico' o 'dimensiona la instalación de este local'."
category: energia
tags: ["electricidad", "baja-tension", "conductores", "protecciones", "cuadro-electrico", "puesta-a-tierra", "motores", "averias"]
---

# Instalaciones eléctricas profesionales

## Cuándo usar
- Calcular o comprobar la sección de un circuito: nuevo, ampliación o tirada larga.
- Elegir y coordinar protecciones: automático, diferencial, SPD y guardamotor.
- Interpretar un cuadro que salta, calienta, zumba o huele a quemado.
- Medir aislamiento, bucle, consumo o armónicos y decidir si hay avería.
- Documentar la instalación con esquema unifilar y etiquetado para el mantenimiento.
- Si el encargo es generar o almacenar energía, pasa a energia-solar-fotovoltaica, baterias-y-bms o sistemas-fuera-de-red.

## Magnitudes, unidades y formulario mínimo
| Magnitud | Símbolo | Unidad | Clave práctica |
|---|---|---|---|
| Tensión | U | V | 230 V fase-neutro y 400 V entre fases en redes 230/400 V |
| Corriente | I | A | valor eficaz en alterna; en continua, valor medio |
| Potencia activa | P | W | la que hace trabajo y factura el contador |
| Potencia reactiva | Q | VAr | la que intercambian bobinas y condensadores |
| Potencia aparente | S | VA | la que dimensiona cables, transformadores y alternadores |
| Factor de potencia | cos φ | — | P/S; vale 1 en continua y en carga resistiva pura |

- S = √(P² + Q²); Q = P · tan φ; cos φ = P / S.
- Monofásico: P = U · I · cos φ → I = P / (U · cos φ).
- Trifásico equilibrado: P = √3 · U · I · cos φ → I = P / (√3 · U · cos φ).
- Continua: P = U · I, sin reactiva ni cos φ; la sección se elige igual, por ampacidad y caída.
- Caída de tensión: monofásico ΔU = 2 · L · I · cos φ / (γ · S); trifásico ΔU = √3 · L · I · cos φ / (γ · S).
- Conductividad γ: cobre 56, aluminio 35 m/(Ω·mm²). L en m, S en mm², ΔU en V; e (%) = 100 · ΔU / U. En tiradas largas la caída decide la sección antes que la ampacidad.

## Previsión de cargas y potencia de diseño
- **Potencia instalada (Pi)**: suma de potencias nominales de todo lo conectado. **Potencia demandada (Pd)** = Σ (Pi × ks).
- El factor de simultaneidad ks es la decisión que más mueve el presupuesto y el tamaño de la acometida.
| Tipo de local | ks habitual | Comentario |
|---|---|---|
| Vivienda | 0,5-0,7 | nunca enciende todo a la vez |
| Oficina | 0,7-0,9 | iluminación y clima mandan |
| Local comercial | 0,6-0,8 | añade escaparate y cámaras frigoríficas |
| Taller o industria | 0,6-0,9 | mide con analizador antes de ampliar |

- Grados de electrificación de vivienda, cifras orientativas: básico ≈ 5.750 W, elevado ≈ 9.200 W, elevado con calefacción eléctrica o aire acondicionado ≈ 14.490 W. Confirma la denominación y el valor en tu reglamento local.
- **Corriente de diseño** Ib = Pd / (U · cos φ). Regla de oro de toda la instalación: **Ib ≤ In ≤ Iz**, con In el calibre del automático e Iz la ampacidad corregida del cable.

## Dimensionado de conductores
Ampacidad orientativa de cobre con aislamiento PVC, dos conductores cargados, instalación empotrada en tubo:
| Sección (mm²) | 1,5 | 2,5 | 4 | 6 | 10 | 16 | 25 | 35 | 50 |
|---|---|---|---|---|---|---|---|---|---|
| Iz base (A) | 15 | 21 | 27 | 36 | 50 | 66 | 84 | 104 | 125 |

- En bandeja al aire y con aislamiento XLPE estas cifras suben del orden de 20-40 %; en agrupamiento y a alta temperatura bajan.
- Factores de corrección: temperatura 40 °C → 0,87-0,91; dos circuitos agrupados → 0,80; tres → 0,70; cuatro a seis en bandeja densa → 0,57-0,65; cable rodeado de aislante térmico → 0,5-0,75. Iz = Iz base × k_temp × k_agrup.
- Caída máxima admisible: alumbrado 3 %, fuerza y tomas 5 %, y 4-5 % en el total desde la acometida.

**Procedimiento en 6 pasos**
1. Calcula Ib con Pd y el cos φ real, no con el nominal del aparato.
2. Estima la longitud real del trazado de ida y vuelta (L), no la distancia en línea recta.
3. Tantea una sección y aplica los factores de corrección hasta obtener Iz.
4. Comprueba ampacidad: Iz corregida ≥ In del automático elegido.
5. Calcula la caída de tensión con la fórmula y la sección tanteada.
6. Si e (%) supera el límite, sube sección o parte el circuito, y vuelve a comprobar ampacidad antes de fijar In.

**Longitud máxima práctica** (cobre, cos φ = 1, de L = ΔU · γ · S / (2 · I) en monofásico): 16 A con 2,5 mm² y 3 % → ≈ 30 m; 16 A con 2,5 mm² y 5 % → ≈ 50 m; 25 A con 6 mm² y 5 % → ≈ 77 m; 40 A con 10 mm² y 5 % → ≈ 32 m.

## Protecciones y coordinación
| Elemento | Curva o tipo | Se elige así |
|---|---|---|
| Automático curva B | disparo 3-5 In | alumbrado y tomas resistivas, líneas largas |
| Automático curva C | 5-10 In | uso general, pequeños motores, iluminación LED |
| Automático curva D | 10-20 In | transformadores, bombas, grandes motores |
| Diferencial 30 mA | AC, A, F o B | obligatorio en tomas y locales húmedos |
| Diferencial 300 mA | selectivo tipo S | cabecera contra incendio, aguas arriba del de 30 mA |
| Diferencial tipo A o B | A: continua pulsante; B: continua lisa | cargadores, variadores y fotovoltaica |

- **Poder de corte**: 6 kA en vivienda, 10-25 kA en industria cerca del transformador. Si la Ik presunta lo supera, el aparato puede soldarse cerrado.
- **Selectividad**: In aguas arriba ≥ 1,25-1,6 × In aguas abajo, con curva igual o más lenta y diferencial selectivo en cabecera. Sin esto, un cortocircuito en un enchufe apaga la nave entera.
- **Puesta a tierra**: conductor de protección continuo hasta cada toma; mide la resistencia con telurómetro o medidor de bucle. Cuanto menor sea, antes dispara el diferencial y menor es la tensión de contacto.
- **Sobretensiones**: SPD tipo 1 en acometida con pararrayos, tipo 2 en cuadro principal y tipo 3 junto al equipo sensible; añade protección contra sobretensión permanente si la red es inestable.
- **Motores**: guardamotor o relé térmico ajustado a la intensidad de placa, clase 10 para arranque normal y clase 20-30 para arranque pesado.

## Cuadros, esquema unifilar y canalizaciones
- Orden en el cuadro: entrada → interruptor general → diferenciales → automáticos de circuito → salidas; etiqueta cada circuito con nombre y calibre real.
- El unifilar indica potencia, sección, longitud, calibre, curva, diferencial asociado y punto de tierra de cada circuito. Sin longitudes no sirve para diagnosticar.
- Reserva de espacio: 20-30 % de módulos libres y al menos un diferencial sin usar.
- Tubo empotrado: diámetro ≥ 1,5 × el diámetro del haz de cables y relleno máximo del 40 % de la sección útil; en industrial, bandeja o canaleta con fuerza separada de señal y datos.
- Grados de protección: IP44 en exterior cubierto y zonas húmedas, IP55 con polvo y salpicaduras, IP65-IP66 en lavado y exterior expuesto; IK 08 o superior donde pueda haber golpes.
- En baño y cocina respeta los volúmenes de la zona de agua: tomas fuera de la ducha o bañera y con diferencial de 30 mA. Confirma los límites exactos en tu reglamento.

## Motores y factor de potencia
| Arranque | Corriente de arranque | Par | Cuándo usarlo |
|---|---|---|---|
| Directo | 5-8 In | 100 % | motores pequeños si la red lo admite |
| Estrella-triángulo | ≈ 1/3 de In | ≈ 1/3 | arranque suave con carga ligera |
| Variador de frecuencia | ≤ 1,5 In | control total | caudal variable y ahorro real de energía |

- Si al arrancar parpadea el alumbrado, la sección, el transformador o la curva de la protección son cortos.
- Corrección del cos φ con condensadores: Qc = P · (tan φ1 − tan φ2); evita sobrecompensar en vacío. Con variador, cable apantallado con pantalla a tierra en ambos extremos.

## Medición y diagnóstico
| Instrumento | Qué mide | Cómo interpretarlo |
|---|---|---|
| Multímetro | tensión, continuidad, resistencia | tensión que cae al cargar delata sección o conexión mala |
| Pinza amperimétrica | corriente por conductor | abrazando fase y neutro marca 0: es fuga, no consumo |
| Medidor de aislamiento | resistencia a 500 V CC | por debajo de 0,5 MΩ hay que buscar el tramo dañado |
| Comprobador de bucle | Zs e Ik presunta | verifica que la protección dispara en tiempo |
| Analizador de redes | cos φ, THD, desequilibrio, picos | registra 24-72 h antes de decidir una ampliación |

- Un desequilibrio sostenido superior al 2 % en trifásica castiga motores y electrónica; un cos φ bajo con consumo alto apunta a motores o fuentes conmutadas.

## Seguridad en el trabajo eléctrico
- **Cinco reglas de oro**: 1) desconectar, 2) bloquear y etiquetar, 3) verificar ausencia de tensión con instrumento probado, 4) poner a tierra y en cortocircuito, 5) señalizar y delimitar la zona.
- Nunca trabajes con tensión por comodidad; si es imprescindible, guantes aislantes, herramienta aislada, alfombra y una segunda persona pendiente.
- Arco eléctrico: el riesgo crece con la corriente de cortocircuito y la proximidad. Ropa ignífuga, pantalla facial y distancia de seguridad; retira anillos, reloj y cadenas.
- EPI mínimo: guantes dieléctricos, calzado aislante, gafas, casco y detector de tensión.
- Electrocución: corta la tensión o aparta a la víctima con material aislante, nunca con las manos; llama a emergencias, valora respiración y pulso e inicia reanimación si no respira. Las quemaduras eléctricas se ven pequeñas por fuera y son graves por dentro: siempre valoración médica.
- La normativa de secciones, denominaciones de instalaciones, boletines y trámites cambia por país y municipio: confírmala con la reglamentación local vigente y con un instalador habilitado antes de certificar.

**Mantenimiento y búsqueda de averías.** Método ordenado: **síntoma → zona → sección → componente**. Mide antes de desmontar y anota cada lectura.
| Síntoma | Causa probable |
|---|---|
| Salta el diferencial solo con un circuito | humedad o aislamiento dañado en ese tramo o aparato |
| Salta el diferencial de forma aleatoria | nevera, lavadora o fuente con fuga intermitente |
| Salta el automático al arrancar un motor | curva rápida, térmico mal ajustado o arranque pesado |
| Salta el automático sin carga | cortocircuito, cable pinzado o aparato averiado |
| Tensión baja al conectar cargas | sección insuficiente, empalme flojo o neutro degradado |
| Cable o borne caliente | terminal mal apretado, sección corta o armónicos |
| Consumo permanente con todo apagado | fuga a tierra, antiparasitario o timbre |

- Mantenimiento preventivo: reapriete de bornes con par, limpieza de cuadros, prueba de diferenciales con su botón, medición anual de aislamiento y termografía con carga; antes de sustituir un aparato, mide.

## Errores típicos
- Elegir la sección solo por ampacidad e ignorar la caída en tiradas largas.
- Subir el amperaje del automático para que no salte: el cable acaba siendo la protección.
- Ajustar el térmico por encima de la intensidad de placa del motor.
- Un único diferencial para toda la instalación: cualquier fuga deja la casa a oscuras.
- Diferencial tipo AC en circuitos con variador o cargador de vehículo.
- Dar por buena una pica de tierra vieja y oxidada sin medirla.
- Empalmes con cinta en lugar de bornera o manguito: punto caliente garantizado.
- Agrupar circuitos en un tubo sin aplicar el factor de corrección.
- Olvidar el neutro, el conductor de protección o la reserva de módulos del cuadro.

## Checklist antes de entregar
1. ¿Está calculada Ib con la potencia demandada y no con la instalada?
2. ¿Se cumple Ib ≤ In ≤ Iz con los factores de corrección aplicados?
3. ¿Verifica la caída por circuito con la longitud real del trazado?
4. ¿Tiene cada circuito protección y sección coherentes con su uso?
5. ¿Hay diferencial de 30 mA en tomas y zonas húmedas, con el tipo adecuado en cargadores y variadores?
6. ¿Es selectiva la cascada de protecciones entre cabecera y circuitos?
7. ¿Está medida y documentada la resistencia de puesta a tierra?
8. ¿Hay SPD en la acometida y junto a los equipos sensibles?
9. ¿Queda reserva de módulos, están etiquetados los circuitos y actualizado el unifilar?

## Continuar el trabajo
- energia-solar-fotovoltaica
- baterias-y-bms
- sistemas-fuera-de-red
- automatizacion-redes
- esp32
