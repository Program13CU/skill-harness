---
name: php-profesional
description: "Escribe y revisa PHP 8.2+ con tipos estrictos, Composer, PSR-12 y PDO seguro. Usala para modernizar codigo legacy, evitar inyeccion SQL y XSS, decidir estructura de proyecto, y montar analisis estatico con PHPStan y pruebas con PHPUnit en Windows."
category: programacion
tags: ["php", "php8", "composer", "psr-12", "phpstan", "pdo", "security"]
---

# PHP profesional (8.2 / 8.3 / 8.4)

## Cuando usar
- Escribir o refactorizar PHP, incluido codigo legacy de PHP 5/7.
- Hay que revisar seguridad (SQL, XSS, subida de ficheros, sesiones).
- Hay que decidir framework, estructura o estrategia de despliegue.
- Se quiere pasar de "funciona" a "se puede mantener".

## Localizar PHP y Composer (no asumas rutas)
1. `where php` / `php -v`, y `where composer` / `composer --version`.
2. Si no estan en PATH, busca en instalaciones habituales y portables: `C:\php*`, `C:\xampp\php`,
   `C:\wamp64\bin\php\*`, `~/.config/composer`, `/usr/bin`, `/usr/local/bin`, `~/scoop/apps`,
   cualquier carpeta portable en el escritorio o en un disco de datos, o la carpeta `php` del
   paquete que uses (XAMPP, WAMP, Laragon y similares traen su propio PHP).
   Composer tambien puede estar como `composer.phar` suelto: buscalo por nombre.
3. Si hay varias versiones, usa la que pida el proyecto (`composer.json` → `require.php`) y dilo.
4. Si no aparecen, **pregunta al usuario** donde estan (instaladas o portables).
5. La base de datos y el servidor web se detectan igual: `where mysql`, `where nginx`, `where httpd`.
   Si vienen dentro de un paquete (XAMPP, Laragon, WAMP), usa las rutas de ese paquete.

Procedimiento completo: skill `descubrir-herramientas`.

## Reglas de codigo
- **`declare(strict_types=1);`** en la primera linea de cada fichero.
- **Tipos en todo**: parametros, retornos, propiedades. `?Type` para nulables,
  `readonly` para inmutables, `enum` para conjuntos cerrados, `match` en vez de `switch`.
- **PSR-12** de formato y PSR-4 de autoload. Un fichero, una clase, namespace coherente.
- **Inyeccion de dependencias** por constructor; nada de `new` de servicios dentro de otro.
- **Nada de superglobales dentro de la logica**: normaliza `$_POST`/`$_GET` en el borde.
- **Salida escapada siempre**: `htmlspecialchars($s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8')`
  o el escapado del motor de plantillas. Escapar en la vista, no al guardar.
- **SQL con PDO y parametros nombrados**. Nunca concatenes variables en la consulta,
  aunque "vengan de un formulario interno".
- **Subidas de fichero**: valida extension Y tipo real (`finfo`), guarda fuera del webroot,
  renombra con un id aleatorio, limita tamano.

## Estructura recomendada
```
src/            -> codigo con namespace App\
tests/          -> PHPUnit
public/         -> unico directorio expuesto (index.php)
config/         -> configuracion por entorno, sin secretos en el repo
var/            -> cache y logs (fuera de public)
```
- `composer.json` con `autoload.psr-4` y `scripts` para lint/test/analyse.
- Secretos por variables de entorno; `.env` fuera del control de versiones.

## Verificacion
```
php -l src/Archivo.php
vendor\bin\phpstan analyse src --level=8
vendor\bin\php-cs-fixer fix --dry-run --diff
vendor\bin\phpunit
composer audit
```
- `composer audit` en CI: las dependencias con CVE se arreglan o se justifican.
- OPcache activado en produccion; `opcache.validate_timestamps=0` solo tras desplegar.

## Errores tipicos
- Comparaciones `==` con tipos mezclados: usa `===`.
- `empty()`/`isset()` como sustituto de un contrato de tipos.
- Consultas N+1 en bucles con el ORM.
- `include` con rutas relativas: usa `__DIR__` y el autoload.
- Errores silenciados con `@`: si hay que silenciar, es que el diseno esta mal.

## Referencias
- Manual oficial: https://www.php.net/manual/es/
- PSR-12: https://www.php-fig.org/psr/psr-12/
- PHPStan: https://phpstan.org/