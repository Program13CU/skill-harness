---
name: gui-escritorio
description: "Disena e implementa interfaces de escritorio para programas de PC (Qt/PySide6, WPF/WinForms, Tkinter, Electron) con jerarquia visual clara, DPI y accesibilidad correctos. Usala al crear una ventana, elegir toolkit, arreglar layouts que se rompen al redimensionar, o empaquetar la app para Windows."
category: diseno
tags: ["gui", "escritorio", "qt", "pyside6", "wpf", "tkinter", "ux"]
---

# Interfaces de escritorio para programas de PC

## Cuando usar
- Hay que crear la interfaz de una aplicacion de escritorio.
- Hay que elegir toolkit (Qt, WPF, WinForms, Tkinter, Electron, Flutter) segun el caso.
- Una ventana se ve mal al escalar, al cambiar de DPI o en pantallas pequenas.
- Hay que empaquetar y distribuir el binario.

## Eleccion de toolkit
| Situacion | Recomendacion | Motivo |
|---|---|---|
| App Python con controles ricos | PySide6 (Qt 6, LGPL) | widgets maduros, Designer, alto DPI |
| App Python sencilla o interna | Tkinter | cero dependencias, arranca en cualquier Windows |
| App .NET nativa Windows | WPF + MVVM | integracion SO, XAML, accesibilidad |
| Equipo web, UI muy custom | Electron / Tauri | HTML/CSS, pero pesa mas |
| Multiplataforma con rendimiento | Flutter Desktop | pintado propio, buen escalado |

## Reglas de diseno que no se negocian
- **Jerarquia**: una accion primaria por pantalla. Si hay tres botones igual de llamativos,
  no hay ninguna.
- **Espaciado con escala**: 4 / 8 / 12 / 16 / 24 / 32 px. Nada de margenes inventados.
- **Tipografia**: una familia, tres tamanos (cuerpo, subtitulo, titulo) y dos pesos.
- **Contraste**: minimo 4.5:1 en texto normal, 3:1 en texto grande (WCAG AA).
- **Estados explicitos**: normal, hover, foco, pulsado, deshabilitado, error. El foco
  visible siempre, tambien con teclado.
- **Feedback**: toda accion de mas de 300 ms muestra progreso; toda accion destructiva pide
  confirmacion y ofrece deshacer cuando sea posible.
- **Navegacion por teclado**: Tab ordenado, Enter/Esc con significado, atajos documentados.

## Alto DPI y escalado
- Qt: `QApplication.setAttribute(Qt.AA_EnableHighDpiScaling)` y tamanos en `pt`, no en px.
- WPF: `UseLayoutRounding`, `SnapsToDevicePixels`, tamanos en unidades independientes.
- Tkinter: `tk scaling` y fuentes nombradas; evita `place()` con pixeles fijos.
- Nunca fijes ventanas mas anchas que 1280x720 sin scroll ni layout adaptable.

## Layout correcto
- Usa `QHBoxLayout/QVBoxLayout/QGridLayout`, `Grid` en WPF, `grid`/`pack` en Tkinter.
  `absolute positioning` solo para canvas o juegos.
- Define minimos sensatos (`setMinimumSize`) y deja que el contenido mande en el maximo.
- Separa la UI de la logica: modelo/vista, senales y slots, comandos. La UI nunca hace
  consultas a base de datos directamente.

## Empaquetado en Windows
- Python: `pyinstaller --noconsole --onedir app.py` (onedir arranca mas rapido que onefile);
  o `briefcase` para instalador MSI.
- .NET: `dotnet publish -c Release -r win-x64 --self-contained false`.
- Electron: `electron-builder` con `nsis`.
- Firma el ejecutable si se distribuye fuera del equipo; sin firma, SmartScreen bloquea.

## Errores tipicos
- Rejillas con tamanos fijos que se rompen al traducir el texto.
- Iconos como PNG de 16 px escalados a 48: usa SVG o un set multi-resolucion.
- Bloquear el hilo de UI con trabajo largo: usa hilos y senales.
- Dialogos sin boton por defecto ni Esc: el usuario se queda atrapado.

## Referencias
- Qt for Python: https://doc.qt.io/qtforpython-6/
- WPF / XAML: https://learn.microsoft.com/dotnet/desktop/wpf/
- WCAG contraste: https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html