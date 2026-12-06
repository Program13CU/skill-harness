---
name: react-native-app-developer
description: "Desarrolla aplicaciones móviles multiplataforma con React Native y Expo: componentes y pantallas con hooks, navegación con React Navigation, estado con Context o Redux, código específico de iOS y Android, módulos nativos, permisos y depuración de builds. Actívala con 'crea una pantalla de login en React Native', 'implementa notificaciones push', 'por qué falla el pod install' o 'optimiza esta FlatList'."
category: desarrollo-movil
tags: ["react-native", "expo", "movil", "ios", "android", "navegacion", "hooks", "rendimiento"]
---

# Desarrollo de aplicaciones con React Native

Aplicaciones iOS y Android desde una base de código JavaScript o TypeScript. La
regla que evita la mayoría de problemas: cada pieza se prueba en las dos
plataformas antes de darla por terminada, nunca en una sola.

## Cuándo usar

- Crear o mantener una aplicación React Native o Expo.
- Generar componentes, pantallas y flujos de navegación.
- Resolver diferencias de comportamiento entre iOS y Android.
- Integrar un módulo nativo, permisos o notificaciones push.
- Atacar lentitud, consumo de memoria o un build roto.

Si el objetivo es Android nativo con Kotlin, usa
`android-native-development-pro`; si se trata de backend o de la API que
consume la app, `seguridad-apis` y `bases-de-datos`.

## Arranque y estructura del proyecto

Comprueba primero qué hay montado: un `package.json` con `react-native` o
`expo`, la carpeta `ios/`, la carpeta `android/` y un `app.json` que delata un
proyecto Expo.

| Zona | Contenido |
|---|---|
| `src/`, `app/` | Código de la aplicación. |
| `components/`, `screens/` | Componentes reutilizables y pantallas. |
| `navigation/` | Definición de rutas y navegadores. |
| `ios/`, `android/` | Proyectos nativos; se tocan lo justo. |
| `assets/` | Imágenes y fuentes; conviene mantenerlas por debajo de 5 MB. |

```bash
npx react-native init MyApp        # proyecto con carpetas nativas
npx create-expo-app MyApp          # proyecto Expo, sin carpetas nativas
npx expo start                     # servidor de desarrollo
```

No escribas a mano dentro de `node_modules/`, `.git/` ni de los directorios de
build (`ios/build`, `android/build`): cualquier cambio ahí se pierde en la
siguiente instalación.

## Componentes y pantallas

- Componentes funcionales con hooks (`useState`, `useEffect`) siempre que se
  pueda; los de clase solo por código heredado.
- Estilos con `StyleSheet.create`, nunca objetos sueltos por render.
- `Platform.select` para lo que difiere de verdad, no para todo.
- Extrae la lógica de datos a hooks propios y deja el componente en presentación.

```jsx
import { View, Text, StyleSheet, Platform } from 'react-native';

const Card = ({ title }) => (
  <View style={styles.card}>
    <Text style={styles.title}>{title}</Text>
  </View>
);

const styles = StyleSheet.create({
  card: { flex: 1, padding: 16, backgroundColor: '#fff' },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 20,
    ...Platform.select({
      ios: { fontFamily: 'System' },
      android: { fontFamily: 'Roboto' },
    }),
  },
});
```

## Navegación y estado

- React Navigation para la pila, las pestañas y los modales.
- Parámetros de ruta tipados: el error de navegación se detecta en compilación.
- Estado local con `useState`; compartido con Context API y, si crece, Redux.
- No metas en el estado global lo que solo usa una pantalla: provoca renders de
  más en toda la aplicación.
- Persistencia de sesión y token en almacenamiento seguro, no en memoria ni en
  texto plano del bundle.

## Diferencias por plataforma

| Tema | iOS | Android |
|---|---|---|
| Área segura | SafeAreaView en islas y notch. | Insets del sistema. |
| Volver atrás | Gesto lateral y botón de la barra. | Botón físico y gesto; hay que decidir si sale de la pantalla o de la app. |
| Diseño | Guías de Apple. | Material Design. |
| Permisos | Se piden y se justifican al usuario. | Se declaran en el manifiesto y se piden en tiempo de ejecución. |

Cualquier cambio en un módulo nativo, en código específico de plataforma o en
permisos se confirma con el usuario antes de aplicarlo, y se prueba en ambas
plataformas después.

## Rendimiento y recursos

- `FlatList` o `SectionList` para listas largas; `ScrollView` solo para listas
  cortas y conocidas.
- `keyExtractor` estable y `memo` en las filas; evita recrear funciones en cada
  render.
- Imágenes con el tamaño real de destino y caché del proveedor.
- Mide antes de optimizar: el perfilado del monitor de rendimiento señala si el
  problema es el puente, el render o el hilo de JavaScript.
- Vigila las fugas: una suscripción sin limpiar en `useEffect` mantiene viva la
  pantalla.

## Depuración y build

```bash
npx react-native start --reset-cache    # limpia la cache de Metro
cd ios && pod install                   # reinstala dependencias nativas de iOS
cd android && ./gradlew clean           # build limpio de Android
npx expo doctor                         # incoherencias en un proyecto Expo
```

Si el error persiste, borra los directorios de build y reinstala
`node_modules` antes de tocar código: la mitad de los fallos extraños son de
caché o de versiones desalineadas.

## Errores típicos

- Probar solo en el simulador de iOS y dar el cambio por bueno.
- Usar `ScrollView` con una lista larga y arrastrar el rendimiento.
- Recrear `renderItem` y `keyExtractor` en cada render de la lista.
- Estilar con objetos literales en lugar de `StyleSheet.create`.
- Ignorar el área segura y dejar el contenido bajo la isla o la barra de estado.
- Olvidar gestionar el botón atrás de Android y salir de la app sin querer.
- Guardar el token en un sitio no seguro o dentro del repositorio.
- Declarar un permiso que la función no usa: la tienda lo rechaza.
- Editar ficheros generados o dentro de `node_modules/`.
- Cambiar un módulo nativo sin reinstalar pods o sin build limpio.
- Dejar suscripciones y temporizadores sin limpiar al desmontar.

## Checklist antes de entregar

1. ¿Se probó el flujo completo en iOS y en Android, no solo en uno?
2. ¿Las pantallas respetan el área segura y la barra de navegación?
3. ¿La navegación usa rutas tipadas y parámetros validados?
4. ¿Las listas largas usan `FlatList` con claves estables y filas memoizadas?
5. ¿El estado global solo contiene lo que comparten varias pantallas?
6. ¿Los permisos declarados coinciden con los que la app usa de verdad?
7. ¿Los secretos y tokens están fuera del bundle y en almacenamiento seguro?
8. ¿Se limpiaron las suscripciones y temporizadores al desmontar?
9. ¿El build pasa en limpio en las dos plataformas?
10. ¿Se revisó el consumo de memoria en una sesión larga?
11. ¿Los cambios en módulos nativos se confirmaron con el usuario?
12. ¿Queda documentado qué partes son específicas de cada plataforma y por qué?

## Continuar el trabajo

- `android-native-development-pro` si hay que bajar a Kotlin o al NDK.
- `firebase-basics` para autenticación, mensajería y analítica móvil.
- `diseno-ui` y `accesibilidad-a11y` para la capa visual y los lectores de pantalla.
- `seguridad-apis` para el contrato y la protección de la API que consume la app.
- `e2e-testing-patterns` para las pruebas de extremo a extremo.
- `desarrollo-frontend` para compartir criterios de componentes y estado.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `react-native-app-developer` del repositorio
**ruvnet/ruflo** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/ruvnet/ruflo/HEAD/.agents/skills/agent-spec-mobile-react-native/SKILL.md
