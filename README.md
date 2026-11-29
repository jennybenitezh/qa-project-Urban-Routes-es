# Pruebas Automatizadas — Urban Routes (Sprint 9)

## Descripción del proyecto

Suite de pruebas automatizadas de extremo a extremo (E2E) para el flujo de solicitud de taxi en **Urban Routes**. Cada caso de prueba se ejecuta de forma independiente en una sesión limpia del navegador, validando desde la configuración de direcciones y selección de tarifa **Comfort** hasta la confirmación del número de teléfono, registro de tarjeta de crédito, envío de mensaje al conductor, solicitud de manta y pañuelos, agregado de helados, apertura del modal de búsqueda y espera de la información del conductor asignado.

## Estructura del proyecto

- `data.py`: datos de prueba (direcciones de origen y destino, teléfono, tarjeta y mensaje para el conductor).
- `helpers.py`: funciones auxiliares de soporte, incluyendo `retrieve_phone_code` para obtener el código de confirmación vía logs de red/CDP.
- `pages.py`: clase `UrbanRoutesPage` con los localizadores, acciones de flujo y métodos de consulta (`get_*` / `is_*`) para las validaciones.
- `main.py`: clase `TestUrbanRoutes` con los 9 escenarios de prueba (`test_1` a `test_9`) y aserciones.
- `README.md`: documentación del proyecto y guía de ejecución.

## Tecnologías y técnicas utilizadas

- **Lenguaje y entorno:** Python 3.14 con PyCharm.
- **Automatización web:** Selenium WebDriver (`Options`, `WebDriverWait`, `expected_conditions`, `Keys`, `By`) y captura de logs de rendimiento (`goog:loggingPrefs`) / CDP (`Network.getResponseBody`) para interceptar el código de confirmación telefónica (`retrieve_phone_code`).
- **Framework de pruebas:** `pytest` con `setup_method()` y `teardown_method()` para aislar cada prueba en una instancia limpia del navegador.
- **Patrón de diseño:** Page Object Model (POM), separando los datos en `data.py`, la función auxiliar en `helpers.py`, los localizadores, acciones y consultas en `pages.py` (`UrbanRoutesPage`), y las pruebas en `main.py` (`TestUrbanRoutes`).
- **Estrategias de localización:** Uso combinado de `By.ID`, `By.CLASS_NAME`, `By.XPATH` y `By.CSS_SELECTOR`.

## Cómo ejecutar las pruebas

1. **Instalar dependencias (si aún no están instaladas):**
   Desde la raíz del proyecto en Windows PowerShell:

   ```powershell
   py -m pip install selenium pytest 
   
```

2. **Configurar la URL del servidor:**
   Asegúrate de tener actualizada la URL activa del entorno en `data.py`.

3. **Ejecutar las pruebas:**

   ```powershell
   py -m pytest main.py -v
   ```