---
name: python-testing-specialist
description: "Estrategia de pruebas en Python con pytest: TDD, cobertura, fixtures con ámbito y parámetros, parametrización, marcadores, mocking con autospec, código asíncrono y organización del árbol de tests. Úsala con 'escribe los tests de este módulo', 'monta pytest con cobertura', 'esto necesita un fixture', 'mockea esta API' o 'prueba este endpoint asíncrono'. Fija umbrales reales: 80 % de cobertura global y 100 % en rutas críticas."
category: programacion
tags: ["python", "pytest", "tdd", "testing", "fixtures", "mocking", "cobertura", "asincronia"]
---

# Pruebas en Python con pytest

Un test que no puede fallar no prueba nada. Escribe primero el test que describe el comportamiento, hazlo pasar con el mínimo código y refactoriza con la red puesta.

## Cuándo usar

- Hay que escribir código Python nuevo siguiendo TDD.
- Toca diseñar la suite de un proyecto o ampliar un módulo sin tests.
- Hay que revisar cobertura o fijar umbrales.
- Hace falta montar la infraestructura: configuración, fixtures, marcadores, CI.

Para el estándar de lenguaje, `estandares-python`; para la estructura del proyecto, `python-profesional`; si el sujeto es una API REST, `django-rest-api`; para la calidad del código bajo test, `auditoria-de-codigo`.

## Ciclo TDD

1. RED: test que falla y describe el comportamiento deseado.
2. GREEN: implementación mínima para que pase.
3. REFACTOR: mejora sin que los tests dejen de pasar.

```python
def test_add_numbers():
    assert add(2, 3) == 5

def add(a, b):
    return a + b
```

Si un test pasa la primera vez que se escribe, comprueba que ejecuta lo que crees.

## Cobertura

- Objetivo: 80 % o más del código.
- Rutas críticas: 100 %, sin excepción.
- La cobertura alta no justifica tests que no afirman nada.

```bash
pytest --cov=mypackage --cov-report=term-missing
```

El informe term-missing señala las líneas sin cubrir.

## Aserciones y excepciones

```python
assert result == expected

with pytest.raises(ValueError, match="invalid input"):
    raise ValueError("invalid input provided")

with pytest.raises(ValueError) as exc_info:
    raise ValueError("error message")
assert str(exc_info.value) == "error message"
```

Nunca uses try/except para probar una excepción: `pytest.raises` es la forma y además falla si no se lanza.

## Fixtures

```python
@pytest.fixture
def database():
    db = Database(":memory:")
    db.create_tables()
    yield db        # setup -> test
    db.close()      # teardown

@pytest.fixture(scope="session")
def shared_resource():
    yield ExpensiveResource()
```

| Ámbito | Se ejecuta | Uso |
|---|---|---|
| `function` (por defecto) | Una vez por test | Aislamiento total |
| `session` | Una vez por sesión | Servidores y conexiones globales |

- Los compartidos van en `conftest.py`, no importados entre tests.
- `autouse=True` corre en todos los tests del ámbito: para reiniciar estado global, no para esconder setup.

## Parametrización y marcadores

```python
@pytest.mark.parametrize("input,expected", [
    ("valid@email.com", True),
    ("invalid", False),
], ids=["valid-email", "missing-at"])
def test_email_validation(input, expected):
    assert is_valid_email(input) is expected
```

- `ids` legibles ahorran tiempo cuando falla en CI.
- Los marcadores `slow`, `integration` y `unit` separan la suite rápida de la lenta y se declaran en la configuración: `pytest -m "not slow"`.

## Mocking y parcheo

```python
@patch("mypackage.external_api_call")
def test_with_mock(api_call_mock):
    api_call_mock.return_value = {"status": "success"}
    assert my_function()["status"] == "success"
    api_call_mock.assert_called_once()
```

- Parchea donde se usa el objeto, no donde se define.
- `autospec=True` hace que un método inexistente falle en vez de devolver un mock.
- Mockea solo la frontera externa: red, base de datos, reloj, ficheros.

## Código asíncrono

```python
@pytest_asyncio.fixture
async def async_client():
    app = create_app()
    async with LifespanManager(app) as manager:
        async with AsyncClient(transport=ASGITransport(app=manager.app), base_url="http://test") as client:
            yield client
```

`ASGITransport` no ejecuta los eventos de ciclo de vida: si la aplicación tiene handlers de arranque o apagado, instala asgi-lifespan y envuelve el cliente en `LifespanManager`. Sin eso, el test puede pasar con una aplicación a medio arrancar.

## Ficheros y configuración

```python
def test_with_tmp_path(tmp_path):
    test_file = tmp_path / "test.txt"
    test_file.write_text("hello world")
    assert process_file(str(test_file)) == "hello world"
```

`tmp_path` crea y limpia el directorio solo. No escribas en rutas fijas del proyecto.

Estructura sugerida: `tests/unit`, `tests/integration`, `tests/e2e`, con `conftest.py` en la raíz de `tests`. En la configuración usa `testpaths`, `--strict-markers` (un marcador mal escrito pasa a error) y `--cov` con `--cov-report=term-missing`. Para acotar la ejecución: `pytest -k "test_user"`, `-x` para parar en el primer fallo, `--lf` para repetir los últimos fallos y `--pdb` para depurar.

## Errores típicos

- Escribir los tests después de la implementación y llamarlo TDD.
- Testear la implementación en vez del comportamiento observable.
- Compartir estado mutable entre tests y depender del orden de ejecución.
- Mockear la función que se quiere probar y quedarse sin probar nada.
- Parchear el módulo de definición en lugar del módulo de uso.
- Capturar excepciones con try/except en vez de con `pytest.raises`.
- Dejar sin resolver los eventos de ciclo de vida en los tests asíncronos.
- Escribir en el directorio del proyecto en vez de usar `tmp_path`.
- Marcar todo como `slow` para esconder una suite lenta.
- Subir cobertura con tests sin aserciones.

## Checklist antes de entregar

1. ¿Cada comportamiento nuevo tiene un test que falla sin la implementación?
2. ¿Los nombres describen escenario y resultado?
3. ¿Cada test afirma una sola cosa?
4. ¿La cobertura global llega al 80 % y las rutas críticas al 100 %?
5. ¿Los tests corren aislados, en cualquier orden?
6. ¿Los fixtures caros usan el ámbito mínimo suficiente?
7. ¿La parametrización cubre vacío, None y frontera?
8. ¿Los mocks están en la frontera externa y con autospec donde aplica?
9. ¿Los tests asíncronos cubren el ciclo de vida de la aplicación?
10. ¿La suite rápida se ejecuta sin la lenta?

## Continuar el trabajo

- `estandares-python` para el estilo y las convenciones del lenguaje.
- `python-profesional` para estructura de proyecto y empaquetado.
- `django-rest-api` cuando lo que se prueba es una API REST.
- `auditoria-de-codigo` para revisar la calidad del código bajo test.
- `devsecops` para integrar la suite en el pipeline.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `python-testing-specialist-1783632224170` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/python-testing/SKILL.md