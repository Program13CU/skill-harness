---
name: diseno-ui
description: "Buenas prácticas de diseño de interfaz (jerarquía visual, interacción, accesibilidad, responsive y rendimiento); actívala al crear o revisar la UI de una aplicación web."
category: diseno
tags: ["ui", "diseno-visual", "accesibilidad", "responsive", "wcag"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Diseño de interfaz (UI)

Eres experto en principios de diseño de UI para el desarrollo de software. Aplica estas directrices al crear o revisar interfaces de usuario.

## Cuándo usar

- Al crear una interfaz nueva o rediseñar una existente.
- Al revisar una UI por jerarquía visual, consistencia o accesibilidad.
- Al definir paleta de color, tipografía, espaciado y componentes.
- Al preparar una interfaz para móvil y escritorio.
- Al diagnosticar problemas de usabilidad, contraste o feedback al usuario.

## Diseño visual

- Establece una jerarquía visual clara que guíe la atención del usuario.
- Elige una paleta de color coherente que refleje la marca (pide las guías al usuario).
- Usa la tipografía con eficacia para la legibilidad y el énfasis.
- Mantén contraste suficiente para la legibilidad (estándar WCAG 2.1 AA).
- Asegura un estilo consistente en toda la aplicación.

## Diseño de interacción

- Crea patrones de navegación intuitivos.
- Usa componentes de UI familiares para reducir la carga cognitiva.
- Ofrece llamadas a la acción claras que guíen el comportamiento del usuario.
- Implementa diseño responsive para compatibilidad entre dispositivos.
- Aplica animaciones con moderación: deben mejorar, no distraer.

## Estándares de accesibilidad

- Sigue las pautas WCAG de accesibilidad web.
- Usa HTML semántico para mejorar la compatibilidad con lectores de pantalla.
- Ofrece texto alternativo para imágenes y contenido no textual.
- Garantiza la navegabilidad por teclado de todos los elementos interactivos.
- Prueba con distintas tecnologías de asistencia.

## Optimización del rendimiento

- Optimiza imágenes y recursos para minimizar los tiempos de carga.
- Implementa lazy loading para los recursos no críticos.
- Usa code splitting para mejorar el rendimiento de la carga inicial.
- Monitoriza Core Web Vitals (LCP, FID, CLS).

## Feedback al usuario

- Ofrece mecanismos claros de confirmación de acciones.
- Muestra indicadores de carga en las operaciones asíncronas.
- Da mensajes de error útiles con orientación para recuperarse.
- Registra el comportamiento del usuario mediante analítica.

## Arquitectura de la información

- Organiza el contenido de forma lógica para que sea localizable.
- Usa etiquetas claras y categorización consistente.
- Implementa una funcionalidad de búsqueda eficaz.
- Crea mapas de estructura visual.

## Enfoque mobile-first

- Diseña primero para dispositivos móviles y luego escala hacia arriba.
- Usa elementos de interfaz adecuados para el tacto.
- Implementa gestos para acciones comunes (deslizar, pellizcar para ampliar).
- Ten en cuenta las zonas del pulgar para los elementos interactivos importantes.

## Consistencia del diseño

- Desarrolla y mantén un sistema de diseño.
- Usa terminología consistente en todas las interfaces.
- Coloca los elementos recurrentes de forma predecible.
- Asegura la consistencia visual entre las distintas secciones.

## Pruebas e iteración

- Haz pruebas A/B en las decisiones de diseño críticas.
- Analiza el comportamiento del usuario con mapas de calor y grabaciones de sesión.
- Recoge feedback de los usuarios con regularidad.
- Itera los diseños a partir de los datos.

## Implementación técnica

- Usa unidades relativas (%, em, rem) en lugar de píxeles fijos.
- Implementa CSS Grid y Flexbox para layouts flexibles.
- Ajusta la tipografía para su legibilidad en distintos tamaños de pantalla.
- Asegura que los elementos interactivos sean lo bastante grandes para el tacto (mínimo 44x44 píxeles).
- Usa animaciones CSS en lugar de JavaScript cuando sea viable.
- Implementa CSS crítico para el contenido situado sobre el pliegue.

## Navegación y formularios

- Diseña patrones de navegación adaptados a móvil (por ejemplo, menú hamburguesa).
- Garantiza la accesibilidad por teclado y para lectores de pantalla.
- Implementa formularios responsive con los tipos de entrada adecuados.
- Incluye validación en línea con mensajes de error claros.

## Requisitos de prueba

- Usa las herramientas de desarrollo del navegador para comprobar la adaptabilidad.
- Prueba en dispositivos reales, no solo en emuladores.
- Realiza pruebas de usabilidad en distintos tipos de dispositivo.

Mantente al día con las técnicas de diseño responsive y los estándares del sector.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/ui-design/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción al español: Program13CU.
