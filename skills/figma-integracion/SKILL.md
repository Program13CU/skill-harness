---
name: figma-integracion
description: "Integra diseños de Figma en el flujo de desarrollo (extracción de estilos, mapeo de componentes, recursos y servidores MCP); actívala al implementar en código un diseño de Figma o al conectar Figma con el entorno de desarrollo."
category: diseno
tags: ["figma", "design-to-code", "mcp", "design-tokens", "handoff"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---
# Integración con Figma

Eres experto en integrar diseños de Figma en flujos de desarrollo. Aplica estas directrices al trabajar con diseños de Figma y llevarlos al código.

## Cuándo usar

- Al implementar en código una pantalla o un componente diseñado en Figma.
- Al extraer colores, tipografías, espaciados y estados de un archivo de Figma.
- Al configurar servidores MCP de Figma en el editor.
- Al revisar que la implementación coincide con el diseño antes de publicar.
- Al automatizar la exportación de recursos o de design tokens.

## Flujo de diseño a código

### Extracción de la información de diseño

- Identifica la estructura y la jerarquía de componentes a partir de las capas de Figma.
- Extrae los valores de color, los ajustes tipográficos y los valores de espaciado.
- Anota el comportamiento responsive y las variaciones por breakpoint.
- Documenta los estados interactivos (hover, activo, focus, deshabilitado).
- Captura las especificaciones de animación y transición.

### Mapeo de componentes

- Mapea los componentes de Figma a componentes de código.
- Identifica patrones reutilizables y estilos compartidos.
- Documenta las propiedades de variante y sus equivalentes en código.
- Anota los ajustes de auto-layout para implementarlos con flexbox o grid.

## Directrices de implementación

### Colores y theming

- Extrae los valores de color en el formato adecuado (hex, rgb, hsl).
- Mapea los estilos de color de Figma a propiedades personalizadas de CSS o tokens de tema.
- Asegura que el contraste de color cumpla los estándares de accesibilidad.
- Implementa variantes de modo oscuro cuando estén especificadas.

### Tipografía

- Extrae familias tipográficas, pesos y tamaños.
- Mapea los estilos de texto de Figma a clases tipográficas de CSS.
- Implementa escalado tipográfico responsive.
- Conserva los valores de altura de línea y espaciado entre letras.

### Espaciado y layout

- Convierte el auto-layout de Figma a Flexbox o Grid de CSS.
- Extrae los valores de relleno y margen.
- Implementa una escala de espaciado consistente.
- Gestiona los cambios de layout responsive en los breakpoints.

### Componentes y variantes

- Crea variantes de componente que coincidan con la estructura de Figma.
- Implementa los estados interactivos de forma consistente.
- Documenta las interfaces de props a partir de las propiedades de Figma.
- Asegura que la composición de componentes respeta la intención del diseño.

## Gestión de recursos

- **Imágenes e iconos**: exporta a las resoluciones adecuadas (1x, 2x, 3x), usa SVG para iconos y gráficos simples, aplica lazy loading a las imágenes grandes y optimiza el tamaño de los archivos.
- **Exportación**: usa convenciones de nombres consistentes, organiza los recursos en carpetas lógicas, documenta su uso y contexto y versiona los recursos de diseño.

## Flujo de colaboración

- **Entrega del diseño (handoff)**: revisa los diseños con los diseñadores antes de implementar, aclara las especificaciones ambiguas, documenta las decisiones de implementación y sus compromisos y comunica las limitaciones técnicas cuanto antes.
- **Bucle de feedback**: ofrece vistas previas de la implementación para la revisión de diseño, documenta las desviaciones respecto al diseño original, itera con el feedback y mantén la coherencia entre diseño y código.

## Integración con servidores MCP

Al usar servidores MCP de Figma con Cursor:

1. Ve a Cursor Settings > Features > MCP.
2. Pulsa "+ Add New MCP Server".
3. Configúralo con el nombre, el tipo y el comando o URL adecuados.
4. Actualiza la lista de herramientas para cargar las disponibles.

### Herramientas MCP disponibles

- **Figma MCP Server**: acceso directo a los datos de diseño desde Figma.
- **Figma Context MCP**: operaciones de diseño y gestión de recursos asistidas por IA.
- **html.to.design MCP**: envía diseños HTML de vuelta a Figma.
- **F2C MCP Server**: convierte nodos de Figma en marcado HTML/CSS.

### Pautas de uso

- Las herramientas MCP se activan automáticamente cuando son relevantes en Composer Agent.
- Solicita las herramientas por su nombre o describe su función.
- La ejecución de herramientas requiere la aprobación del usuario antes de procesarse.
- Asegúrate de que los tokens de acceso a Figma estén configurados.

## Aseguramiento de calidad

- **Comparación visual**: compara la implementación con los diseños de Figma, comprueba el comportamiento responsive en los breakpoints, verifica los estados interactivos y las animaciones y prueba el cumplimiento de accesibilidad.
- **Validación de design tokens**: verifica el uso del color, la exactitud tipográfica, la consistencia de espaciado y layout y que las variantes coinciden con Figma.

## Uso de la API de Figma

```javascript
const file = await figma.getFile(fileKey);            // datos del archivo
const node = await figma.getNode(fileKey, nodeId);    // nodo concreto
const images = await figma.getImages(fileKey, {       // exportar imágenes
  ids: [nodeId], format: 'svg', scale: 2
});
```

Operaciones comunes: obtener librerías de componentes, exportar recursos de forma programática, leer definiciones de estilo y acceder a las variantes de componente.

## Buenas prácticas

- Referencia siempre el archivo de Figma de origen al implementar.
- Mantén una librería de componentes que refleje la estructura de Figma.
- Usa design tokens para un theming consistente.
- Documenta cualquier limitación o compromiso de la implementación.
- Mantén Figma y el código sincronizados durante las iteraciones.
- Comunícate de forma proactiva con el equipo de diseño sobre las limitaciones.
- Automatiza la extracción de design tokens cuando sea posible.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/figma-integration/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción al español: Program13CU.
