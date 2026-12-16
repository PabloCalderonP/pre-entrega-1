# Pre-entrega 1 — Cliente de LLM asíncrono

**Curso:** AI Engineering — Coderhouse 2026  
**Alumno:** Pablo Calderón

## Descripción

Aplicación desarrollada en Python que permite interactuar con
diferentes proveedores de modelos de lenguaje (LLM) mediante
una interfaz común y programación asíncrona.

El proyecto permite realizar consultas en modo normal y streaming,
incorporando validación de datos, gestión de errores y reintentos
automáticos.

La consulta utilizada como ejemplo es:

> ¿Qué es la entropía?

## Funcionalidades

- Integración con OpenAI y Anthropic.
- Cliente Mock para realizar pruebas sin consumir créditos.
- Programación asíncrona mediante asyncio.
- Generación de respuestas completas y en streaming.
- Validación de datos mediante Pydantic.
- Configuración mediante variables de entorno.
- Selección del proveedor mediante el patrón Factory.
- Gestión de errores de autenticación y conexión.
- Reintentos automáticos con espera exponencial.
- Control del tiempo máximo de espera.

## Tecnologías utilizadas

- Python 3.12 o superior.
- Asyncio.
- OpenAI SDK.
- Anthropic SDK.
- Pydantic.
- Pydantic Settings.

Entorno de desarrollo probado con Python 3.15.3 y macOS.

## Estructura del proyecto

```text
pre-entrega-1/
├── schemas.py
├── config.py
├── base.py
├── cliente_mock.py
├── cliente_openai.py
├── cliente_anthropic.py
├── fabrica.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Descripción de los archivos

| Archivo | Función |
|---|---|
| schemas.py | Definición y validación de datos. |
| config.py | Configuración y lectura de variables de entorno. |
| base.py | Contrato abstracto común para los clientes. |
| cliente_mock.py | Simulación de respuestas sin conexión a una API. |
| cliente_openai.py | Integración asíncrona con OpenAI. |
| cliente_anthropic.py | Integración asíncrona con Anthropic. |
| fabrica.py | Selección del proveedor y gestión de reintentos. |
| main.py | Ejecución principal del programa. |
| requirements.txt | Dependencias del proyecto. |
| .env.example | Plantilla de configuración. |
| .gitignore | Exclusión de archivos privados y temporales. |

## Instalación

### 1. Descargar el proyecto

Clonar este repositorio o descargarlo desde GitHub y abrir
una terminal en la carpeta del proyecto.

### 2. Crear el entorno virtual

macOS / Linux:

```bash
python3 -m venv .venv
```

Windows:

```powershell
py -m venv .venv
```

### 3. Activar el entorno virtual

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### 5. Configurar las variables de entorno

Crear un archivo .env utilizando la plantilla .env.example.

macOS / Linux:

```bash
cp .env.example .env
```

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

## Configuración

El archivo .env permite seleccionar el proveedor y configurar
las credenciales.

```env
LLM_PROVIDER=mock

OPENAI_API_KEY=
OPENAI_MODEL=gpt-6-luna

ANTHROPIC_API_KEY=
ANTHROPIC_MODEL=claude-haiku-5-5
```

### Proveedores disponibles

| Proveedor | Valor de LLM_PROVIDER | Requiere API Key |
|---|---|---|
| Mock | mock | No |
| OpenAI | openai | Sí |
| Anthropic | anthropic | Sí |

El proveedor predeterminado es mock, por lo que se puede
ejecutar el proyecto sin disponer de credenciales.

Para utilizar OpenAI o Anthropic se debe configurar la clave
correspondiente y disponer de acceso al modelo seleccionado.

## Ejecución

Con el entorno virtual activado, ejecutar:

```bash
python main.py
```

El programa realiza una consulta en modo normal y otra en
modo streaming.

### Ejecutar con diferentes proveedores

En macOS y Linux se puede cambiar temporalmente el proveedor
desde la terminal.

#### Mock

```bash
LLM_PROVIDER=mock python main.py
```

#### OpenAI

```bash
LLM_PROVIDER=openai python main.py
```

#### Anthropic

```bash
LLM_PROVIDER=anthropic python main.py
```

Las consultas realizadas mediante proveedores reales pueden
generar costes asociados al consumo de sus API.

## Ejemplo de ejecución

```text
=== MODO NORMAL ===

[mock] La entropía es una magnitud física relacionada
con el número de configuraciones microscópicas posibles
de un sistema.

=== MODO STREAMING ===

La entropía es una magnitud física relacionada con el
número de configuraciones microscópicas posibles de un
sistema.
```

En el modo streaming, el contenido se muestra progresivamente.

## Validación de datos

El proyecto utiliza Pydantic para validar los siguientes modelos.

### ChatMessage

- Roles permitidos: system, user y assistant.
- Contenido con una longitud mínima de un carácter.

### GenerationParams

- Temperature entre 0 y 2, ambos incluidos.
- Max_tokens superior a 0.
- Temperatura opcional, con valor predeterminado None.
- Máximo de tokens predeterminado de 300.

### ModelResponse

Estructura común de respuesta para todos los proveedores,
formada por el nombre del proveedor y el contenido generado.

## Gestión de errores y resiliencia

La aplicación contempla los siguientes escenarios:

- Claves API incorrectas.
- Claves API ausentes.
- Proveedores desconocidos.
- Errores temporales de conexión.
- Límites de solicitudes.
- Errores internos del proveedor.
- Tiempo de espera agotado.

La generación normal incorpora una política de hasta tres
intentos en la aplicación, con un tiempo máximo de 30 segundos
por intento y una espera exponencial de 2 y 4 segundos.

El streaming dispone de control de excepciones y un límite
de tiempo de 30 segundos.

## Pruebas realizadas

- Generación normal con Mock, OpenAI y Anthropic.
- Streaming con los tres proveedores.
- Validación de parámetros incorrectos.
- Validación de roles y mensajes vacíos.
- Gestión de credenciales incorrectas.
- Gestión de credenciales ausentes.
- Gestión de proveedores desconocidos.
- Simulación de errores temporales.
- Recuperación mediante reintentos automáticos.
- Agotamiento de los intentos disponibles.

## Seguridad

Las claves API se almacenan en el archivo local .env.

Este archivo está excluido del repositorio mediante .gitignore.

Se utiliza SecretStr de Pydantic para evitar la exposición
accidental de credenciales al imprimir la configuración.

El archivo .env.example contiene únicamente una plantilla
sin credenciales reales.