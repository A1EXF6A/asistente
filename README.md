# Asistente Gemini

Aplicacion de escritorio para Windows que captura la pantalla completa al pulsar una tecla y envia la imagen a Gemini para obtener una respuesta breve. Esta disenada para preguntas de opcion multiple y muestra la respuesta en una ventana pequena, sin bordes y siempre visible durante unos segundos.

## Caracteristicas

- Captura completa de la pantalla con `Pillow` (`ImageGrab`).
- Envio de la captura a la API de Gemini.
- Reintentos con varios modelos y API keys.
- Cambios automaticos ante errores de cuota, modelo no disponible o respuesta vacia.
- Resultado mostrado en una ventana compacta de Tkinter.
- Registro de progreso y errores en la consola.

## Requisitos

- Windows.
- Python 3.10 o superior.
- Una o varias API keys de Google Gemini.
- Conexion a internet.

## Instalacion

Desde PowerShell, dentro del directorio del proyecto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install keyboard pillow google-genai
```

Si la ejecucion esta bloqueada por la directiva de PowerShell, puedes activar temporalmente el entorno con:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Configuracion

Abre `asistente2.py` y reemplaza los valores de ejemplo en `GEMINI_API_KEYS`:

```python
GEMINI_API_KEYS = [
    "tu_api_key_1",
    "tu_api_key_2",
]
```

Puedes indicar una sola API key o varias. La aplicacion descartara los valores vacios y recorrera las claves disponibles si encuentra errores de cuota.

> [!WARNING]
> No publiques las API keys ni subas claves reales al repositorio. Si una clave se ha publicado accidentalmente, revocala y genera una nueva desde Google AI Studio.

El script usa el siguiente conjunto de modelos:

- `gemini-3.1-flash-lite`
- `gemini-3.8-flash`
- `gemini-3.7-flash`
- `gemini-3.6-flash`
- `gemini-3.5-flash`
- `gemini-3.1-pro-preview`

Los modelos pueden cambiar con el tiempo. Si un modelo deja de existir o no esta disponible para la cuenta, el programa intentara continuar con el siguiente.

## Ejecucion

Ejecuta la aplicacion desde una consola:

```powershell
python asistente2.py
```

Tambien puedes iniciar el archivo en segundo plano con:

```powershell
pythonw asistente2.py
```

Controles:

- `X`: capturar la pantalla y consultar Gemini.
- `Esc`: cerrar el programa.
- Clic sobre la ventana de respuesta: cerrarla antes del temporizador.

La ventana de respuesta se cierra automaticamente despues de dos segundos.

## Funcionamiento

1. Captura toda la pantalla.
2. Convierte la imagen a PNG en memoria.
3. Envia la imagen a Gemini junto con una instruccion que solicita exclusivamente una letra.
4. Prueba las claves y los modelos configurados si ocurre un error.
5. Muestra la respuesta normalizada en mayusculas.

Si no se obtiene respuesta, se mostrara `SIN RESPUESTA`. Si se produce un error general, se mostrara `ERROR GEMINI`.

## Solucion de problemas

### No se encuentra ninguna API key

El script requiere al menos una cadena distinta de vacio en `GEMINI_API_KEYS`.

### Error de permisos al capturar o usar teclas

Ejecuta la consola como administrador. Algunas aplicaciones pueden bloquear la captura global o los atajos.

### Todos los modelos fallan

Comprueba que:

- La API key sea valida.
- La API este habilitada para la cuenta.
- La cuenta tenga cuota disponible.
- Al menos uno de los nombres de modelo incluidos este disponible para tu proyecto.

### La tecla no responde

Ejecuta el programa directamente con Python desde una consola interactiva y confirma que no exista otro proceso que haya registrado el mismo atajo.

## Uso responsable

Esta herramienta puede ser util para practicar o revisar preguntas, pero no debe usarse para obtener respuestas automaticas en examenes, evaluaciones o procesos cuya normativa lo prohiba.
