# Reglas comunes para una UI profesional + lista de comprobación previa a la entrega

Cargue este archivo antes de la entrega final de UI de apps nativas o móviles (iOS/Android/React Native/Flutter), o cuando el usuario indique que la UI «no parece profesional» y la causa no sea evidente a partir de la tabla de prioridades de SKILL.md.

**Aviso de alcance:** todo lo que sigue está orientado a la UI de apps nativas o móviles. Para patrones de interacción de web y escritorio, use en su lugar `references/quick-reference.md` (agnóstico de stack): estas tablas dan por supuestos objetivos táctiles, áreas seguras y convenciones de gestos de plataforma que no se aplican tal cual a la web de escritorio.

Estos son problemas que se pasan por alto con frecuencia y que hacen que la UI parezca poco profesional.

## Iconos y elementos visuales

| Regla | Estándar | Evitar | Por qué importa |
|------|----------|--------|----------------|
| **Nada de emoji como iconos estructurales** | Use iconos vectoriales (p. ej., Lucide, react-native-vector-icons, @expo/vector-icons). | Usar emojis (🎨 🚀 ⚙️) para la navegación, los ajustes o los controles del sistema. | Los emojis dependen de la fuente, son inconsistentes entre plataformas y no se pueden controlar mediante tokens de diseño. |
| **Solo recursos vectoriales** | Use SVG o iconos vectoriales de la plataforma que escalen con nitidez y admitan temas. | Iconos PNG de mapa de bits que se ven borrosos o pixelados. | Garantiza escalabilidad, representación nítida y adaptabilidad al modo claro y oscuro. |
| **Semántica contextual** | Elija la semántica por el uso, no por el glifo: oculte del árbol de accesibilidad los iconos decorativos situados junto a texto visible; dé una alternativa textual a los iconos independientes con significado; dé un nombre accesible a los controles con icono y exponga el estado seleccionado, pulsado o expandido cuando proceda. | Tratar un nombre de icono como permanentemente decorativo, significativo o interactivo. | El mismo glifo puede cumplir propósitos distintos en componentes distintos. |
| **Estados de interacción estables** | Use transiciones de color, opacidad o elevación para los estados pulsados sin cambiar los límites de la maquetación. | Transformaciones que desplazan la maquetación, mueven el contenido circundante o provocan temblor visual. | Evita interacciones inestables y preserva un movimiento fluido y la calidad percibida en móvil. |
| **Logotipos de marca correctos** | Use los recursos oficiales de la marca y siga sus directrices de uso (espaciado, color, espacio de respeto). | Adivinar las rutas del logotipo, recolorearlo sin autorización o modificar sus proporciones. | Evita el uso indebido de la marca y garantiza el cumplimiento legal y de plataforma. |
| **Tamaño de icono coherente** | Defina los tamaños de icono como tokens de diseño (p. ej., icon-sm, icon-md = 24pt, icon-lg). | Mezclar valores arbitrarios como 20pt, 24pt o 28pt al azar. | Mantiene el ritmo y la jerarquía visual en toda la interfaz. |
| **Coherencia de trazo** | Use un ancho de trazo coherente dentro de la misma capa visual (p. ej., 1.5px o 2px). | Mezclar estilos de trazo gruesos y finos de forma arbitraria. | Los trazos incoherentes reducen el pulido y la cohesión percibidos. |
| **Disciplina de relleno frente a contorno** | Use un solo estilo de icono por nivel de jerarquía. | Mezclar iconos rellenos y de contorno en el mismo nivel de jerarquía. | Mantiene la claridad semántica y la coherencia estilística. |
| **Objetivo táctil mínimo** | Use al menos 44pt en iOS y 48dp en Android; amplíe el área de pulsación cuando el icono visual sea más pequeño. | Iconos pequeños sin área de pulsación ampliada, o una única unidad reutilizada entre plataformas. | Se ajusta a las directrices de objetivo específicas de cada plataforma. |
| **Alineación de iconos** | Alinee los iconos con la línea base del texto y mantenga un relleno coherente. | Iconos desalineados o espaciado incoherente a su alrededor. | Evita el sutil desequilibrio visual que reduce la calidad percibida. |
| **Contraste de iconos** | Los iconos con significado y los límites de los controles necesitan al menos 3:1 frente a los colores adyacentes; los iconos decorativos no deben transportar información. | Iconos de bajo contraste que transportan significado o estado. | Aplica el rol de contraste de elementos no textuales en lugar de una regla de tamaño de texto. |

## Interacción (app)

| Regla | Qué hacer | Qué no hacer |
|------|----|----- |
| **Retroalimentación al pulsar** | Ofrezca una retroalimentación clara al pulsar (onda, opacidad o elevación) en 80-150 ms | Ninguna respuesta visual al pulsar |
| **Sincronización de animaciones** | Use tokens compartidos elegidos según la distancia, la complejidad, la plataforma y el contexto del usuario | Una sola duración o curva copiada en todas las transiciones |
| **Foco de accesibilidad** | Asegúrese de que el orden de foco del lector de pantalla coincide con el orden visual y de que las etiquetas son descriptivas | Controles sin etiqueta o recorrido de foco confuso |
| **Claridad del estado deshabilitado** | Use semántica de deshabilitado (atributos `disabled` o nativos equivalentes), énfasis reducido y ninguna acción al pulsar | Controles que parecen pulsables pero no hacen nada |
| **Objetivo táctil mínimo** | Mantenga áreas de pulsación >=44x44pt (iOS) o >=48x48dp (Android) y amplíe el área de pulsación cuando el icono sea más pequeño | Objetivos táctiles diminutos o áreas de pulsación solo con icono sin relleno |
| **Prevención de conflictos de gestos** | Mantenga un gesto principal por región y evite conflictos anidados de pulsación y arrastre | Gestos solapados que provocan acciones accidentales |
| **Controles nativos semánticos** | Prefiera las primitivas interactivas nativas (`Button`, `Pressable`, equivalentes de la plataforma) con los roles de accesibilidad adecuados | Contenedores genéricos usados como controles principales sin semántica |

## Contraste en modo claro y oscuro

| Regla | Qué hacer | Qué no hacer |
|------|----|----- |
| **Legibilidad de superficies (claro)** | Mantenga las tarjetas y superficies claramente separadas del fondo con opacidad o elevación suficientes | Superficies demasiado transparentes que difuminan la jerarquía |
| **Contraste de texto (claro)** | Mantenga un contraste del texto del cuerpo >=4.5:1 frente a las superficies claras | Texto gris de bajo contraste |
| **Contraste de texto (oscuro)** | Mantenga un contraste del texto normal >=4.5:1 en superficies oscuras; 3:1 solo es para texto grande o UI no textual | Texto normal atenuado que queda por debajo del umbral de texto |
| **Visibilidad de bordes y separadores** | Asegúrese de que los separadores son visibles en ambos temas (no solo en modo claro) | Bordes específicos de un tema que desaparecen en uno de los modos |
| **Paridad de contraste de estados** | Mantenga los estados pulsado, enfocado y deshabilitado igual de distinguibles en los temas claro y oscuro | Definir estados de interacción solo para un tema |
| **Tematización basada en tokens** | Use tokens de color semánticos asignados por tema en las superficies, el texto y los iconos de la app | Valores hex codificados por pantalla |
| **Legibilidad de velos y modales** | Mida el resultado compuesto y use un velo lo bastante fuerte para aislar el contenido en primer plano | Reutilizar una opacidad sin comprobar el fondo real |

## Maquetación y espaciado

| Regla | Qué hacer | Qué no hacer |
|------|----|----- |
| **Respeto de las áreas seguras** | Respete las áreas seguras superior e inferior en todas las cabeceras fijas, barras de pestañas y barras de llamada a la acción | Colocar UI fija bajo el notch, la barra de estado o el área de gestos |
| **Holgura frente a las barras del sistema** | Añada espaciado para las barras de estado y navegación y para el indicador de inicio por gestos | Dejar que el contenido pulsable choque con el chrome del sistema operativo |
| **Ancho de contenido coherente** | Mantenga un ancho de contenido predecible por clase de dispositivo (teléfono/tableta) | Mezclar anchos arbitrarios entre pantallas |
| **Ritmo de espaciado de 8dp** | Use un sistema de espaciado coherente de 4/8dp para rellenos, huecos y espaciado entre secciones | Incrementos de espaciado aleatorios sin ritmo |
| **Medida de texto legible** | Mantenga legible el texto de lectura larga en dispositivos grandes (evite párrafos de borde a borde en tabletas) | Texto largo a todo el ancho que perjudica la legibilidad |
| **Jerarquía de espaciado entre secciones** | Defina niveles claros de ritmo vertical (p. ej., 16/24/32/48) según la jerarquía | Niveles de UI similares con espaciado incoherente |
| **Márgenes adaptativos por punto de ruptura** | Aumente los márgenes horizontales en anchos mayores y en orientación apaisada | El mismo margen estrecho en todos los tamaños y orientaciones |
| **Convivencia de desplazamiento y elementos fijos** | Añada márgenes de contenido superior e inferior para que las listas no queden ocultas tras las barras fijas | Contenido desplazable oculto por cabeceras o pies de página pegajosos |

---

## Lista de comprobación previa a la entrega (canónica, la única)

Antes de entregar código de UI de app, verifique cada punto siguiente. Empiece por los pasos de proceso y luego por las casillas de cada área.

### Proceso
- [ ] Ejecuté solo las búsquedas relevantes para la interfaz, como `"keyboard focus modal" --domain ux` para el comportamiento del modal con teclado
- [ ] Revisé `quick-reference.md` §1–§3 (CRÍTICO + ALTO) como pasada final
- [ ] Probé en 375px (teléfono pequeño) y en orientación apaisada
- [ ] Verifiqué el comportamiento con **reduced-motion** activado y con **Dynamic Type** o el tamaño de texto máximo del sistema
- [ ] Comprobé el contraste en modo oscuro de forma independiente (nunca dé por hecho que los valores del modo claro se trasladan)
- [ ] Confirmé que todos los objetivos táctiles son ≥44pt y que no hay contenido oculto tras las áreas seguras

### Calidad visual
- [ ] No se usan emojis como iconos (use SVG en su lugar)
- [ ] Todos los iconos proceden de una familia y un estilo de iconos coherentes
- [ ] Se usan los recursos oficiales de marca con las proporciones y el espacio de respeto correctos
- [ ] Los elementos visuales del estado pulsado no desplazan los límites de la maquetación ni provocan temblor
- [ ] Los tokens semánticos del tema se usan de forma coherente (sin colores codificados por pantalla de forma puntual)

### Interacción
- [ ] Todos los elementos pulsables ofrecen una retroalimentación clara al pulsar (onda, opacidad o elevación)
- [ ] Los objetivos táctiles cumplen el tamaño mínimo (>=44x44pt en iOS, >=48x48dp en Android)
- [ ] La sincronización de las microinteracciones usa tokens compartidos y adecuados a la plataforma y sigue respondiendo en contexto
- [ ] Los estados deshabilitados son visualmente claros y no interactivos
- [ ] El orden de foco del lector de pantalla coincide con el orden visual y las etiquetas interactivas son descriptivas
- [ ] Las regiones de gestos evitan interacciones anidadas o conflictivas (pulsación, arrastre y deslizamiento hacia atrás)

### Modo claro y oscuro
- [ ] El contraste del texto principal es >=4.5:1 tanto en modo claro como oscuro
- [ ] El contraste del texto normal principal y secundario es >=4.5:1 tanto en modo claro como oscuro
- [ ] Los separadores, bordes y estados de interacción son distinguibles en ambos modos
- [ ] El velo de modales y paneles laterales se mide contra el fondo real y preserva la legibilidad del primer plano
- [ ] Ambos temas se prueban antes de la entrega (no se infieren a partir de un único tema)

### Maquetación
- [ ] Se respetan las áreas seguras en cabeceras, barras de pestañas y barras inferiores de llamada a la acción
- [ ] El contenido desplazable no queda oculto tras barras fijas o pegajosas
- [ ] Verificado en teléfono pequeño, teléfono grande y tableta (vertical y apaisado)
- [ ] Los márgenes horizontales se adaptan correctamente al tamaño y la orientación del dispositivo
- [ ] Se mantiene el ritmo de espaciado de 4/8dp en los niveles de componente, sección y página
- [ ] La medida del texto de lectura larga sigue siendo legible en dispositivos grandes (sin párrafos de borde a borde)

### Accesibilidad
- [ ] Los iconos decorativos junto a texto visible se ocultan del árbol de accesibilidad (`aria-hidden="true"` en web o el equivalente nativo)
- [ ] Las imágenes e iconos con significado que no tienen texto visible equivalente cuentan con una alternativa textual
- [ ] Los controles con icono tienen un nombre accesible y anuncian el estado seleccionado, pulsado o expandido cuando proceda
- [ ] Los campos de formulario tienen etiquetas, indicaciones y mensajes de error claros
- [ ] El color no es el único indicador
- [ ] Se admiten el movimiento reducido y el tamaño de texto dinámico sin romper la maquetación
- [ ] La UI pegajosa y las superposiciones no ocultan el foco del teclado
- [ ] Las interacciones de arrastre y de solo deslizamiento tienen alternativas por botón o teclado
- [ ] La autenticación permite gestores de contraseñas y pegado, con una alternativa no cognitiva
- [ ] El contenido de rotación automática tiene controles de pausa y detención, y se detiene al recibir el foco o con movimiento reducido
- [ ] Los formularios fallidos conservan los errores en línea de cada campo; los formularios con varios errores también enfocan un resumen de errores enlazado tras el envío
