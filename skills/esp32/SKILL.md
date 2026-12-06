---
name: esp32
description: "Desarrolla firmware para ESP32 (ESP-IDF y Arduino): estructura de proyecto, particiones, FreeRTOS, WiFi/BLE, perifericos, flasheo y monitor serie en Windows. Usala al crear un firmware, depurar un cuelgue o un reinicio, o elegir entre ESP-IDF y Arduino."
category: infraestructura
tags: ["esp32", "esp-idf", "arduino", "freertos", "platformio", "firmware", "iot"]
---

# ESP32: firmware y puesta en marcha

## Cuando usar
- Crear un proyecto de firmware para ESP32 / ESP32-S3 / ESP32-C3.
- El dispositivo se reinicia solo, se cuelga o no conecta a WiFi.
- Hay que leer sensores, controlar reles, publicar por MQTT.
- Hay que flashear y ver logs en Windows.

## Eleccion de framework
| Necesitas | Usa |
|---|---|
| Control fino, BLE, bajo consumo, produccion | ESP-IDF (oficial) |
| Prototipo rapido con librerias | Arduino-ESP32 |
| Multiplataforma y CI | PlatformIO |
| Placa nueva sin soporte | ESP-IDF primero, luego Arduino |

## Estructura ESP-IDF
```
mi_proyecto/
  CMakeLists.txt
  sdkconfig                 (generado; no editar a mano sin motivo)
  main/
    CMakeLists.txt
    main.c
    Kconfig.projbuild
  components/               (codigo propio reutilizable)
```
```c
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "esp_log.h"
static const char *TAG = "app";

void app_main(void) {
    ESP_LOGI(TAG, "arranque, heap libre=%lu", esp_get_free_heap_size());
    while (1) {
        ESP_LOGD(TAG, "tick");
        vTaskDelay(pdMS_TO_TICKS(1000));
    }
}
```

## Comandos (Windows)
```bat
:: activa el entorno ESP-IDF desde donde lo tengas instalado (no asumas la ruta)
:: busca export.ps1 / export.bat en tu instalacion, o usa %IDF_PATH% si esta definida
<ruta-de-tu-esp-idf>\export.ps1

idf.py set-target esp32s3
idf.py menuconfig
idf.py build
idf.py -p COM5 flash monitor
idf.py -p COM5 monitor          :: solo monitor
idf.py fullclean                :: cuando el build se corrompe
```
- `menuconfig` para particiones, PSRAM, nivel de log y WiFi.
- `idf.py size-components` para ver quien se come la flash.
- PlatformIO: `pio run -t upload -t monitor`.

## FreeRTOS: las tres reglas
1. **Nunca bloquees `app_main`**: crea tareas y sal.
2. **Prioridades**: tarea de red > tarea de control > tarea de log. No pongas todo a la
   misma prioridad y esperes que sea determinista.
3. **Colas para comunicar tareas**, no variables globales. `xQueueSend`/`xQueueReceive`
   con timeout, nunca infinito en tareas que deben seguir vivas.
- `vTaskDelay` cede CPU; `vTaskDelayUntil` mantiene periodo constante.

## WiFi estable
- Reintento con backoff y `esp_wifi_set_ps(WIFI_PS_NONE)` si la latencia importa.
- Guarda credenciales en NVS, no en el binario.
- Vigila el evento `WIFI_EVENT_STA_DISCONNECTED` y reconecta ahi, no en un bucle ciego.
- Para consumo: `light sleep` con `esp_sleep_enable_timer_wakeup`.

## Depuracion
```c
ESP_LOGE(TAG, "fallo: %s", esp_err_to_name(err));
esp_reset_reason();   // PANIC, TASK_WDT, BROWNOUT, DEEPSLEEP...
```
- **Reinicios aleatorios** → revisa brownout (fuente de alimentacion) y watchdog.
- **Panic handler**: `idf.py monitor` decodifica el backtrace automaticamente.
- Habilita `CONFIG_ESP_COREDUMP_ENABLE_TO_FLASH` para analizar cuelgues en campo.
- Cuidado con los pines de strapping (GPIO0, 2, 12, 15) al disenar la placa.

## Errores tipicos
- Alimentar el modulo desde el puerto USB del portatil sin condensadores: reinicios.
- Pines 34-39 son solo entrada; intentar escribir en ellos.
- Usar `delay()` de Arduino dentro de una tarea critica.
- `Serial.print` a 115200 mezclado con logs de IDF a otra velocidad.
- Flashear sin `erase_flash` cuando cambia la tabla de particiones.

## Referencias
- ESP-IDF: https://docs.espressif.com/projects/esp-idf/en/latest/esp32/
- Arduino-ESP32: https://docs.espressif.com/projects/arduino-esp32/en/latest/
- FreeRTOS: https://www.freertos.org/Documentation/RTOS_book.html