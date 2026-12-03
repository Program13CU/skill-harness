# Referencia rápida — conjunto completo de reglas (las 10 categorías)

Cargue este archivo cuando haga una pasada de revisión o auditoría de UI, o cuando necesite la lista de comprobación completa de una categoría más allá de la tabla de prioridades de SKILL.md. Cada regla está también presente literalmente en `data/ux-guidelines.csv` / `data/app-interface.csv` y es accesible mediante la búsqueda `--domain ux` / `--domain web`: este archivo es un índice estático para escanear rápidamente sin ida y vuelta de búsqueda.

## Referencia rápida

### 1. Accesibilidad (CRÍTICO)

- `color-contrast` - Ratio mínimo de 4.5:1 para texto normal (texto grande 3:1); Material Design
- `focus-states` - Anillos de foco visibles en los elementos interactivos (2–4px; Apple HIG, MD)
- `alt-text` - Texto alternativo descriptivo para imágenes con significado
- `aria-labels` - aria-label para botones solo con icono; accessibilityLabel en nativo (Apple HIG)
- `icon-context` - La semántica depende del uso: los iconos decorativos junto a texto visible se ocultan del árbol de accesibilidad; los iconos con significado necesitan una alternativa textual; los controles con icono necesitan un nombre accesible y el estado aplicable
- `keyboard-nav` - El orden de tabulación coincide con el orden visual; compatibilidad completa con teclado (Apple HIG)
- `form-labels` - Use label con atributo for
- `skip-links` - Enlace para saltar al contenido principal para usuarios de teclado
- `heading-hierarchy` - h1→h6 secuencial, sin saltarse niveles
- `color-not-only` - No transmita información solo con color (añada icono o texto)
- `dynamic-type` - Admita el escalado de texto del sistema; evite el truncado a medida que crece el texto (Apple Dynamic Type, MD)
- `reduced-motion` - Respete prefers-reduced-motion; reduzca o desactive las animaciones cuando se solicite (Apple Reduced Motion API, MD)
- `voiceover-sr` - accessibilityLabel/accessibilityHint con significado; orden de lectura lógico para VoiceOver y lectores de pantalla (Apple HIG, MD)
- `escape-routes` - Ofrezca cancelar o atrás en modales y flujos de varios pasos (Apple HIG)
- `keyboard-shortcuts` - Preserve los atajos del sistema y de accesibilidad; ofrezca alternativas de teclado para arrastrar y soltar (Apple HIG)
- `focus-not-obscured` - La UI pegajosa, las superposiciones y los banners no deben ocultar el control que tiene el foco del teclado (WCAG 2.2 AA)
- `focus-not-obscured-enhanced` - Mantenga visible el componente enfocado al completo (WCAG 2.2 AAA)
- `focus-appearance` - Verifique el área del indicador de foco y el contraste de estado 3:1; un foco visible por sí solo no basta (WCAG 2.2 AAA)
- `dragging-alternative` - Toda acción de arrastre controlada por el autor necesita una alternativa de puntero único y de teclado (WCAG 2.2 AA)
- `web-target-size` - Los objetivos de puntero web necesitan 24×24 px CSS o una excepción documentada; no sustituya las unidades nativas (WCAG 2.2 AA)
- `consistent-help` - Los mecanismos de ayuda repetidos mantienen el mismo orden relativo en todo un conjunto de páginas (WCAG 2.2 A)
- `redundant-entry` - Reutilice la información ya facilitada en el mismo proceso salvo que volver a introducirla sea esencial (WCAG 2.2 A)
- `accessible-authentication` - Permita gestores de contraseñas y pegado; ofrezca una vía de autenticación no cognitiva (WCAG 2.2 Minimum, AA). El criterio mejorado AAA no está representado en el conjunto de datos
- `auto-rotation-controls` - Los carruseles y el contenido en movimiento necesitan controles de pausa y detención, y deben detenerse al recibir el foco o con movimiento reducido (WAI)
- `contextual-live-badge-updates` - Anuncie un recuento o estado modificado como una frase contextual completa sin mover el foco; use una única región live o status adecuada y actualizaciones atómicas solo cuando sea necesario

### 2. Táctil e interacción (CRÍTICO)

- `touch-target-size` - Mínimo 44×44pt (Apple) / 48×48dp (Material); amplíe el área de pulsación más allá de los límites visuales si es necesario
- `touch-spacing` - Separación mínima de 8px/8dp entre objetivos táctiles (Apple HIG, MD)
- `hover-vs-tap` - Use clic o pulsación para las interacciones principales; no dependa solo del hover
- `loading-buttons` - Deshabilite el botón durante operaciones asíncronas; muestre un indicador de progreso o una ruleta
- `error-feedback` - Mensajes de error claros junto al problema
- `cursor-pointer` - Añada cursor-pointer a los elementos clicables (Web)
- `gesture-conflicts` - Evite el deslizamiento horizontal sobre el contenido principal; prefiera el desplazamiento vertical
- `tap-delay` - Use touch-action: manipulation para reducir el retardo de 300 ms (Web)
- `standard-gestures` - Use de forma coherente los gestos estándar de la plataforma; no los redefina (p. ej., deslizar hacia atrás o zoom con pinza) (Apple HIG)
- `system-gestures` - No bloquee los gestos del sistema (centro de control, deslizamiento hacia atrás, etc.) (Apple HIG)
- `press-feedback` - Retroalimentación visual al pulsar (onda o resaltado; capas de estado de MD)
- `haptic-feedback` - Use la vibración para confirmaciones y acciones importantes; evite el uso excesivo (Apple HIG)
- `gesture-alternative` - No dependa de interacciones solo por gestos; ofrezca siempre controles visibles para las acciones críticas
- `safe-area-awareness` - Mantenga los objetivos táctiles principales alejados del notch, la Dynamic Island, la barra de gestos y los bordes de la pantalla
- `no-precision-required` - Evite exigir pulsaciones con precisión de píxel en iconos pequeños o bordes finos
- `swipe-clarity` - Las acciones por deslizamiento deben mostrar una afordancia o pista clara (chevron, etiqueta, tutorial)
- `drag-threshold` - Use un umbral de movimiento antes de iniciar el arrastre para evitar arrastres accidentales

### 3. Rendimiento (ALTO)

- `image-optimization` - Use WebP/AVIF, imágenes adaptables (srcset/sizes) y carga diferida de los recursos no críticos
- `image-dimension` - Declare width/height o use aspect-ratio para evitar desplazamientos de maquetación (Core Web Vitals: CLS)
- `font-loading` - Use font-display: swap/optional para evitar texto invisible (FOIT); reserve espacio para reducir el desplazamiento de maquetación (MD)
- `font-preload` - Precargue solo las fuentes críticas; evite abusar del preload en todas las variantes
- `critical-css` - Priorice el CSS visible sin desplazamiento (CSS crítico en línea u hoja de estilos cargada pronto)
- `lazy-loading` - Cargue de forma diferida los componentes que no son el hero mediante importación dinámica o división por rutas
- `bundle-splitting` - Divida el código por ruta o funcionalidad (React Suspense / Next.js dynamic) para reducir la carga inicial y el TTI
- `third-party-scripts` - Cargue los scripts de terceros con async/defer; audite y elimine los innecesarios (MD)
- `reduce-reflows` - Evite lecturas y escrituras frecuentes de la maquetación; agrupe primero las lecturas del DOM y luego las escrituras
- `content-jumping` - Reserve espacio para el contenido asíncrono y evitar saltos de maquetación (Core Web Vitals: CLS)
- `lazy-load-below-fold` - Use loading="lazy" para las imágenes y los medios pesados que quedan por debajo del pliegue
- `virtualize-lists` - Virtualice las listas de 50 elementos o más para mejorar la eficiencia de memoria y el rendimiento del desplazamiento
- `main-thread-budget` - Mantenga el trabajo por fotograma por debajo de unos 16 ms para 60 fps; saque las tareas pesadas del hilo principal (HIG, MD)
- `progressive-loading` - Use pantallas esqueleto o efecto shimmer en lugar de ruletas bloqueantes largas para operaciones de más de 1 s (Apple HIG)
- `input-latency` - Mantenga la latencia de entrada por debajo de unos 100 ms para pulsaciones y desplazamientos (estándar de capacidad de respuesta de Material)
- `tap-feedback-speed` - Ofrezca retroalimentación visual en los 100 ms siguientes a la pulsación (Apple HIG)
- `debounce-throttle` - Use debounce o throttle para eventos de alta frecuencia (desplazamiento, redimensionado, entrada)
- `offline-support` - Ofrezca mensajes de estado sin conexión y un respaldo básico (PWA / móvil)
- `network-fallback` - Ofrezca modos degradados para redes lentas (imágenes de menor resolución, menos animaciones)

### 4. Selección de estilo (ALTO)

- `style-match` - Adecue el estilo al tipo de producto (use `--design-system` para obtener recomendaciones)
- `consistency` - Use el mismo estilo en todas las páginas
- `no-emoji-icons` - Use iconos SVG (Heroicons, Lucide), no emojis
- `color-palette-from-product` - Elija la paleta a partir del producto o el sector (busque `--domain color`)
- `effects-match-style` - Sombras, desenfoque y radios alineados con el estilo elegido (glass, plano, clay, etc.)
- `platform-adaptive` - Respete los modismos de cada plataforma (iOS HIG frente a Material): navegación, controles, tipografía, movimiento
- `state-clarity` - Haga que los estados hover, pulsado y deshabilitado sean visualmente distintos sin salirse del estilo (capas de estado de Material)
- `elevation-consistent` - Use una escala de elevación o sombra coherente para tarjetas, hojas y modales; evite valores de sombra aleatorios
- `dark-mode-pairing` - Diseñe juntas las variantes clara y oscura para mantener coherentes la marca, el contraste y el estilo
- `icon-style-consistent` - Use un único conjunto de iconos o lenguaje visual (grosor de trazo, radio de esquina) en todo el producto
- `system-controls` - Prefiera los controles nativos o del sistema a los totalmente personalizados; personalice solo cuando la marca lo exija (Apple HIG)
- `blur-purpose` - Use el desenfoque para indicar el descarte del fondo (modales, hojas), no como decoración (Apple HIG)
- `primary-action` - Cada pantalla debe tener una sola llamada a la acción principal; las acciones secundarias visualmente subordinadas (Apple HIG)

### 5. Maquetación y adaptabilidad (ALTO)

- `viewport-meta` - width=device-width initial-scale=1 (nunca desactive el zoom)
- `mobile-first` - Diseñe primero para móvil y luego escale a tableta y escritorio
- `breakpoint-consistency` - Use puntos de ruptura sistemáticos (p. ej., 375 / 768 / 1024 / 1440)
- `readable-font-size` - Mínimo 16px de texto de cuerpo en móvil (evita el zoom automático de iOS)
- `line-length-control` - Móvil: 35–60 caracteres por línea; escritorio: 60–75 caracteres
- `horizontal-scroll` - Sin desplazamiento horizontal en móvil; asegúrese de que el contenido cabe en el ancho del viewport
- `spacing-scale` - Use un sistema de espaciado incremental de 4pt/8dp (Material Design)
- `touch-density` - Mantenga el espaciado entre componentes cómodo para el tacto: ni apretado ni propenso a pulsaciones erróneas
- `container-width` - Anchura máxima coherente en escritorio (max-w-6xl / 7xl)
- `z-index-management` - Defina una escala de z-index por capas (p. ej., 0 / 10 / 20 / 40 / 100 / 1000)
- `fixed-element-offset` - La barra de navegación fija o inferior debe reservar un relleno seguro para el contenido subyacente
- `scroll-behavior` - Evite regiones de desplazamiento anidadas que interfieran con la experiencia de desplazamiento principal
- `viewport-units` - Prefiera min-h-dvh a 100vh en móvil
- `orientation-support` - Mantenga la maquetación legible y operable en modo apaisado
- `content-priority` - Muestre primero el contenido esencial en móvil; pliegue u oculte el secundario
- `visual-hierarchy` - Establezca la jerarquía mediante tamaño, espaciado y contraste, no solo con color
- `compact-label-overflow` - Elija insignia, etiqueta de estado, chip de filtro o valor eliminable según su semántica; mantenga disponibles las etiquetas esenciales y avise del truncado inevitable a los usuarios de puntero y teclado
- `chip-collection-reflow` - Ajuste el salto de línea de la colección antes de encoger las etiquetas; convierta un resumen de desbordamiento `+n` en un desplegable operable en lugar de ocultar valores

### 6. Tipografía y color (MEDIO)

- `line-height` - Use 1.5-1.75 para el texto de cuerpo
- `line-length` - Limite a 65-75 caracteres por línea
- `font-pairing` - Empareje las personalidades de las fuentes de titulares y de cuerpo
- `font-scale` - Escala tipográfica coherente (p. ej., 12 14 16 18 24 32)
- `contrast-readability` - Texto más oscuro sobre fondos claros (p. ej., slate-900 sobre blanco)
- `text-styles-system` - Use el sistema tipográfico de la plataforma: estilos Dynamic Type de iOS 11 o roles tipográficos de Material 5 (display, headline, title, body, label) (HIG, MD)
- `weight-hierarchy` - Use el grosor de fuente para reforzar la jerarquía: titulares en negrita (600–700), cuerpo regular (400), etiquetas medium (500) (MD)
- `color-semantic` - Defina tokens de color semánticos (primary, secondary, error, surface, on-surface), no hex en bruto en los componentes (sistema de color de Material)
- `color-dark-mode` - El modo oscuro usa variantes tonales desaturadas o más claras, no colores invertidos; compruebe el contraste por separado (HIG, MD)
- `color-accessible-pairs` - Las parejas primer plano/fondo deben cumplir 4.5:1 (AA) o 7:1 (AAA); use herramientas para verificarlo (WCAG, MD)
- `color-not-decorative-only` - El color funcional (rojo de error, verde de éxito) debe incluir icono o texto; evite el significado basado solo en el color (HIG, MD)
- `truncation-strategy` - Prefiera el salto de línea al truncado; cuando trunque, use puntos suspensivos y ofrezca el texto completo mediante tooltip o expansión (Apple HIG)
- `letter-spacing` - Respete el espaciado entre letras predeterminado de cada plataforma; evite el tracking cerrado en el texto de cuerpo (HIG, MD)
- `number-tabular` - Use cifras tabulares o monoespaciadas en columnas de datos, precios y temporizadores para evitar desplazamientos de maquetación
- `whitespace-balance` - Use el espacio en blanco de forma intencionada para agrupar elementos relacionados y separar secciones; evite el desorden visual (Apple HIG)
- `heading-line-balance` - Use el ajuste equilibrado de líneas en titulares cortos como heurística progresiva controlada por el agente de usuario; mantenga legible el salto de línea natural y nunca fuerce las últimas palabras a ir juntas con espacios no separables indiscriminados
- `long-token-wrapping` - Deje que las URL, los identificadores y el contenido del usuario refluyan con `overflow-wrap: anywhere` y un hijo de texto flex/grid que pueda encogerse; no aplique `word-break: break-all` a la prosa normal

### 7. Animación (MEDIO)

- `duration-timing` - Elija tokens de movimiento compartidos según la distancia, la complejidad, la plataforma y el contexto del usuario; compruebe que la retroalimentación sigue siendo ágil en lugar de tratar un único rango de duración como universal
- `transform-performance` - Use solo transform y opacity; evite animar width, height, top o left
- `loading-states` - Ajuste la retroalimentación a la espera prevista y a las directrices de plataforma o componente; evite tanto indicadores parpadeantes para trabajos casi instantáneos como esperas largas sin explicación
- `excessive-motion` - Anime como máximo 1 o 2 elementos clave por vista
- `easing` - Use desaceleración al llegar, aceleración al salir y movimiento lineal para progreso o rotación de velocidad genuinamente constante
- `motion-meaning` - Toda animación debe expresar una relación causa-efecto, no ser solo decorativa (Apple HIG)
- `state-transition` - Los cambios de estado (hover, activo, expandido, contraído, modal) deben animarse con fluidez, no de golpe
- `continuity` - Las transiciones entre páginas o pantallas deben mantener la continuidad espacial (elemento compartido, deslizamiento direccional) (Apple HIG)
- `parallax-subtle` - Use el parallax con moderación; debe respetar el movimiento reducido y no desorientar (Apple HIG)
- `spring-physics` - Prefiera curvas basadas en muelles o física a las lineales o cubic-bezier para una sensación natural (animaciones fluidas de Apple HIG)
- `exit-faster-than-enter` - Las animaciones de salida deben ser más cortas que las de entrada (aproximadamente el 60–70 % de la duración de entrada) para resultar ágiles (movimiento de MD)
- `stagger-sequence` - Escalone la entrada de los elementos de lista o rejilla 30–50 ms por elemento; evite las apariciones todas a la vez o demasiado lentas (MD)
- `shared-element-transition` - Use transiciones de elemento compartido o hero para la continuidad visual entre pantallas (MD, HIG)
- `interruptible` - Las animaciones deben poder interrumpirse; la pulsación o el gesto del usuario cancela de inmediato la animación en curso (Apple HIG)
- `no-blocking-animation` - Nunca bloquee la entrada del usuario durante una animación; la UI debe seguir siendo interactiva (Apple HIG)
- `fade-crossfade` - Use fundido cruzado para reemplazar contenido dentro del mismo contenedor (MD)
- `scale-feedback` - Escala sutil (0.95–1.05) al pulsar tarjetas y botones pulsables; restáurela al soltar (HIG, MD)
- `gesture-feedback` - El arrastre, el deslizamiento y la pinza deben ofrecer una respuesta visual en tiempo real que siga al dedo (MD Motion)
- `hierarchy-motion` - Use la dirección de translate o scale para expresar la jerarquía: entrar desde abajo = más profundo, salir hacia arriba = volver atrás (MD)
- `motion-consistency` - Unifique globalmente los tokens de duración y easing; todas las animaciones comparten el mismo ritmo y la misma sensación
- `opacity-threshold` - Los elementos que se desvanecen no deben quedarse por debajo de una opacidad de 0.2; o se desvanecen del todo o permanecen visibles
- `modal-motion` - Los modales y hojas deben animarse desde su origen de activación (escala más fundido, o deslizamiento de entrada) para dar contexto espacial (HIG, MD)
- `navigation-direction` - La navegación hacia delante se anima hacia la izquierda o hacia arriba; la de retroceso, hacia la derecha o hacia abajo; mantenga la dirección lógicamente coherente (HIG)
- `layout-shift-avoid` - Las animaciones no deben provocar reflujo de maquetación ni CLS; use transform para los cambios de posición
- `cancellable-state-transitions` - Los cambios de estado rápidos deben cancelar o reemplazar de forma segura las microinteracciones previas, fijar explícitamente el nuevo estado final y no depender nunca de un evento de fin de animación para la corrección

### 8. Formularios y retroalimentación (MEDIO)

- `input-labels` - Etiqueta visible por campo (no solo placeholder)
- `error-placement` - Muestre un error específico debajo del campo correspondiente y conéctelo con aria-describedby
- `submit-feedback` - Estado de carga y después de éxito o error al enviar
- `ime-composition-enter` - Para los atajos personalizados de Enter en web, cancele el comportamiento predeterminado del Enter gestionado antes de la comprobación de isComposing/229; mantenga la confirmación del IME separada del envío, preserve la política de saltos de línea y modificadores, y ofrezca un botón de envío explícito
- `required-indicators` - Marque los campos obligatorios (p. ej., con asterisco)
- `empty-states` - Mensaje útil y acción cuando no hay contenido
- `toast-dismiss` - Cierre automático de los toasts en 3-5 s
- `confirmation-dialogs` - Confirme antes de las acciones destructivas
- `input-helper-text` - Ofrezca texto de ayuda persistente debajo de las entradas complejas, no solo un placeholder (Material Design)
- `disabled-states` - Los elementos deshabilitados usan opacidad reducida (0.38–0.5), cambio de cursor y atributo semántico (MD)
- `progressive-disclosure` - Revele las opciones complejas de forma progresiva; no abrume al usuario de entrada (Apple HIG)
- `inline-validation` - Valide al perder el foco (no en cada pulsación); muestre el error solo cuando el usuario termine de introducir el dato (MD)
- `input-type-keyboard` - Use tipos de entrada semánticos (email, tel, number) para activar el teclado móvil correcto (HIG, MD)
- `password-toggle` - Ofrezca un conmutador para mostrar u ocultar en los campos de contraseña (MD)
- `autofill-support` - Use atributos autocomplete o textContentType para que el sistema pueda autorrellenar (HIG, MD)
- `undo-support` - Permita deshacer en acciones destructivas o masivas (p. ej., toast «Deshacer eliminación») (Apple HIG)
- `success-feedback` - Confirme las acciones completadas con una breve retroalimentación visual (marca de verificación, toast, destello de color) (MD)
- `error-recovery` - Los mensajes de error deben incluir una vía de recuperación clara (reintentar, editar, enlace de ayuda) (HIG, MD)
- `multi-step-progress` - Los flujos de varios pasos muestran un indicador de paso o barra de progreso; permita volver atrás (MD)
- `form-autosave` - Los formularios largos deben guardar borradores automáticamente para evitar la pérdida de datos por un cierre accidental (Apple HIG)
- `sheet-dismiss-confirm` - Confirme antes de cerrar una hoja o modal con cambios sin guardar (Apple HIG)
- `error-clarity` - Los mensajes de error deben indicar la causa y cómo corregirla (no solo «Entrada no válida») (HIG, MD)
- `field-grouping` - Agrupe lógicamente los campos relacionados (fieldset/legend o agrupación visual) (MD)
- `read-only-distinction` - El estado de solo lectura debe ser visual y semánticamente distinto del deshabilitado (MD)
- `focus-management` - Tras un envío fallido con varios errores, enfoque el resumen de errores; sin resumen, enfoque el primer campo no válido
- `error-summary` - Coloque un resumen enfocable en la parte superior tras un envío fallido, enlace cada elemento con su campo no válido y conserve los errores en línea de cada campo
- `touch-friendly-input` - Altura de entrada en móvil ≥44px para cumplir los requisitos de objetivo táctil (Apple HIG)
- `destructive-emphasis` - Las acciones destructivas usan el color semántico de peligro (rojo) y están visualmente separadas de las acciones principales (HIG, MD)
- `toast-accessibility` - Los toasts no deben robar el foco; use aria-live="polite" para el anuncio del lector de pantalla (WCAG)
- `aria-live-errors` - Los errores de formulario usan una región aria-live o role="alert" para notificar a los lectores de pantalla (WCAG)
- `contrast-feedback` - Los colores de los estados de error y éxito deben cumplir un ratio de contraste de 4.5:1 (WCAG, MD)
- `timeout-feedback` - El tiempo de espera agotado de una petición debe mostrar una retroalimentación clara con opción de reintentar (MD)
- `error-clears-on-fix` - Elimine el mensaje de error, el estilo de error y aria-invalid de un campo en cuanto el valor sea válido; una vez que un campo muestra un error, vuelva a comprobarlo en cada entrada y descarte los elementos obsoletos del resumen al reenviar (Baymard, borrador de WCAG 3)
- `no-premature-validation` - No señale un campo antes de que el usuario haya introducido algo y lo haya abandonado; informe de los campos obligatorios vacíos al enviar (Baymard, NN/g, GOV.UK)
- `keep-input-on-error` - Un envío fallido vuelve a mostrar el formulario con todos los valores introducidos, tanto válidos como no válidos; nunca lo restablezca ni lo vacíe (GOV.UK, NN/g)
- `submit-not-pre-disabled` - Mantenga el botón de envío habilitado y muestre qué corregir al hacer clic; deshabilítelo solo mientras la petición está en curso, con una clave de idempotencia (Vercel, GOV.UK)
- `unsaved-changes-guard` - Pregunte antes de salir, cerrar o cancelar con cambios sin guardar, y nunca cuando no haya cambiado nada (Vercel)
- `forgiving-formats` - Recorte los espacios en blanco, ignore espacios, guiones y paréntesis en números y códigos, y acepte acentos y apóstrofos en los nombres (GOV.UK, Vercel)
- `allow-paste` - Nunca bloquee el pegado, tampoco en los campos de contraseña, confirmación y código de un solo uso (Vercel)
- `persistent-errors` - Los errores permanecen hasta que se corrigen o se descartan; los toasts de cierre automático son solo para confirmaciones no críticas (WCAG)
- `dialog-focus` - Mueva el foco al interior de un modal al abrirlo, mantenga el tabulador dentro, ciérrelo con Escape y devuelva el foco al elemento que lo abrió al cerrarlo (WAI-ARIA APG)

### 9. Patrones de navegación (ALTO)

- `bottom-nav-limit` - Navegación inferior: máximo 5 elementos; use etiquetas con iconos (Material Design)
- `drawer-usage` - Use el panel lateral o barra lateral para la navegación secundaria, no para las acciones principales (Material Design)
- `back-behavior` - La navegación hacia atrás debe ser predecible y coherente; preserve el desplazamiento y el estado (Apple HIG, MD)
- `deep-linking` - Debe poder llegarse a todas las pantallas clave mediante enlace profundo o URL para compartir y notificaciones (Apple HIG, MD)
- `tab-bar-ios` - iOS: use la barra de pestañas inferior para la navegación de nivel superior (Apple HIG)
- `top-app-bar-android` - Android: use la barra de aplicación superior con icono de navegación para la estructura principal (Material Design)
- `nav-label-icon` - Los elementos de navegación deben tener icono y etiqueta de texto; la navegación solo con iconos perjudica la descubribilidad (MD)
- `nav-state-active` - La ubicación actual debe resaltarse visualmente (color, grosor, indicador) en la navegación (HIG, MD)
- `nav-hierarchy` - La navegación principal (pestañas o barra inferior) y la secundaria (panel lateral o ajustes) deben estar claramente separadas (MD)
- `modal-escape` - Los modales y hojas deben ofrecer una afordancia clara de cierre o descarte; deslizar hacia abajo para descartar en móvil (Apple HIG)
- `search-accessible` - La búsqueda debe ser fácilmente accesible (barra superior o pestaña); ofrezca consultas recientes o sugeridas (MD)
- `breadcrumb-web` - Web: use migas de pan en jerarquías de 3 o más niveles para facilitar la orientación (MD)
- `state-preservation` - Volver atrás debe restaurar la posición de desplazamiento, el estado de los filtros y la entrada anteriores (HIG, MD)
- `gesture-nav-support` - Admita la navegación por gestos del sistema (deslizar hacia atrás en iOS, atrás predictivo en Android) sin conflictos (HIG, MD)
- `tab-badge` - Use insignias en los elementos de navegación con moderación para indicar no leído o pendiente; elimínelas cuando el usuario los visite (HIG, MD)
- `overflow-menu` - Cuando las acciones superen el espacio disponible, use un menú de desbordamiento o «más» en lugar de apretarlas (MD)
- `bottom-nav-top-level` - La navegación inferior es solo para pantallas de nivel superior; nunca anide subnavegación dentro de ella (MD)
- `adaptive-navigation` - Las pantallas grandes (≥1024px) prefieren barra lateral; las pequeñas usan navegación inferior o superior (Material Adaptive)
- `back-stack-integrity` - Nunca restablezca silenciosamente la pila de navegación ni salte inesperadamente al inicio (HIG, MD)
- `navigation-consistency` - La ubicación de la navegación debe ser la misma en todas las páginas; no cambie según el tipo de página
- `avoid-mixed-patterns` - No mezcle pestañas, barra lateral y navegación inferior en el mismo nivel de jerarquía
- `modal-vs-navigation` - Los modales no deben usarse para flujos de navegación principales; rompen el recorrido del usuario (HIG)
- `focus-on-route-change` - Tras una transición de página, mueva el foco a la región de contenido principal para los usuarios de lector de pantalla (WCAG)
- `persistent-nav` - La navegación esencial debe seguir siendo accesible desde páginas profundas; no la oculte por completo en subflujos (HIG, MD)
- `destructive-nav-separation` - Las acciones peligrosas (eliminar cuenta, cerrar sesión) deben estar visual y espacialmente separadas de los elementos de navegación normales (HIG, MD)
- `empty-nav-state` - Cuando un destino de navegación no esté disponible, explique por qué en lugar de ocultarlo en silencio (MD)

### 10. Gráficos y datos (BAJO)

- `chart-type` - Adecue el tipo de gráfico al tipo de dato (tendencia → líneas, comparación → barras, proporción → circular o de anillo)
- `color-guidance` - Use paletas de color accesibles; evite las parejas solo rojo/verde para usuarios con daltonismo (WCAG, MD)
- `data-table` - Ofrezca una tabla alternativa para la accesibilidad; los gráficos por sí solos no son aptos para lectores de pantalla (WCAG)
- `pattern-texture` - Complemente el color con patrones, texturas o formas para que los datos se distingan sin color (WCAG, MD)
- `legend-visible` - Muestre siempre la leyenda; colóquela cerca del gráfico, no separada por debajo de un pliegue de desplazamiento (MD)
- `tooltip-on-interact` - Ofrezca tooltips o etiquetas de datos al pasar el cursor (Web) o pulsar (móvil) que muestren los valores exactos (HIG, MD)
- `axis-labels` - Etiquete los ejes con unidades y una escala legible; evite etiquetas truncadas o giradas en móvil
- `responsive-chart` - Los gráficos deben refluir o simplificarse en pantallas pequeñas (p. ej., barras horizontales en lugar de verticales, menos marcas)
- `empty-data-state` - Muestre un estado vacío significativo cuando no haya datos («Aún no hay datos» + orientación), no un gráfico en blanco (MD)
- `loading-chart` - Use un marcador de esqueleto o shimmer mientras cargan los datos del gráfico; no muestre un marco de ejes vacío
- `animation-optional` - Las animaciones de entrada de los gráficos deben respetar prefers-reduced-motion; los datos deben ser legibles de inmediato (HIG)
- `large-dataset` - Para 1000 puntos de datos o más, agregue o muestree; ofrezca profundización para el detalle en lugar de representarlo todo (MD)
- `number-formatting` - Use un formato adaptado a la configuración regional para números, fechas y monedas en ejes y etiquetas (HIG, MD)
- `touch-target-chart` - Los elementos interactivos de los gráficos (puntos, segmentos) deben tener un área de pulsación ≥44pt o ampliarse al tocarlos (Apple HIG)
- `no-pie-overuse` - Evite los gráficos circulares o de anillo con más de 5 categorías; cambie a barras para mayor claridad
- `contrast-data` - Líneas y barras de datos frente al fondo ≥3:1; etiquetas de texto de datos ≥4.5:1 (WCAG)
- `legend-interactive` - Las leyendas deben poder pulsarse para alternar la visibilidad de las series (MD)
- `direct-labeling` - Para conjuntos de datos pequeños, etiquete los valores directamente sobre el gráfico para reducir el recorrido visual
- `tooltip-keyboard` - El contenido de los tooltips debe ser accesible por teclado y no depender solo del hover (WCAG)
- `sortable-table` - Las tablas de datos deben admitir ordenación con aria-sort indicando el estado de orden actual (WCAG)
- `axis-readability` - Las marcas de los ejes no deben quedar apretadas; mantenga un espaciado legible y omita marcas automáticamente en pantallas pequeñas
- `data-density` - Limite la densidad de información por gráfico para evitar la sobrecarga cognitiva; divídalo en varios gráficos si es necesario
- `trend-emphasis` - Dé más importancia a las tendencias de los datos que a la decoración; evite degradados y sombras pesados que oculten los datos
- `gridline-subtle` - Las líneas de la cuadrícula deben tener bajo contraste (p. ej., gray-200) para no competir con los datos
- `focusable-elements` - Los elementos interactivos de los gráficos (puntos, barras, sectores) deben ser navegables por teclado (WCAG)
- `screen-reader-summary` - Ofrezca un resumen textual o aria-label que describa la conclusión clave del gráfico para lectores de pantalla (WCAG)
- `error-state-chart` - Un fallo de carga de datos debe mostrar un mensaje de error con acción de reintentar, no un gráfico roto o vacío
- `export-option` - Para productos con muchos datos, ofrezca la exportación de los datos del gráfico a CSV o imagen
- `drill-down-consistency` - Las interacciones de profundización deben mantener una vía de retorno clara y una miga de pan de jerarquía
- `time-scale-clarity` - Los gráficos de series temporales deben etiquetar claramente la granularidad temporal (día/semana/mes) y permitir cambiarla
- `map-attribution` - Mantenga visible al cargar la atribución de teselas y datos del mapa web (y el logotipo de Mapbox con teselas de Mapbox); nunca la oculte con CSS (OSMF, Mapbox)
- `map-text-alternative` - Nombre la región del mapa y añada un resumen textual más una lista de elementos o tabla que siga a los filtros (WCAG)
- `map-keyboard-no-drag` - Las flechas desplazan, +/- hacen zoom, los marcadores son enfocables, y hay botones de zoom y entrada de búsqueda o coordenadas para que no haga falta arrastrar (WCAG)
- `map-not-color-alone` - El estado y las categorías del mapa necesitan un icono, forma, patrón o etiqueta además del tono; use esquemas seguros para daltonismo (WCAG)
- `normalized-choropleth` - Los rellenos de coropletas muestran tasas o densidades, nunca recuentos brutos; muestre los totales con símbolos proporcionales
- `map-color-ramps` - Rampas secuenciales o perceptualmente uniformes, sin arcoíris; la luminosidad sigue al mapa base; mapa base atenuado y datos con máxima intensidad
- `map-popup-text` - Represente los atributos de las entidades en las ventanas emergentes como texto (setDOMContent/setText), no como HTML interpolado (XSS)
- `map-clustering` - Agrupe los puntos densos con recuentos en zoom bajo; sirva los geo datos grandes como teselas vectoriales en lugar de un GeoJSON enorme
- `map-reduced-motion` - Mantenga los vuelos de cámara como algo no esencial y omita los bucles de animación personalizados del mapa con prefers-reduced-motion
