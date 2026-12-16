import asyncio

from fabrica import (
    crear_cliente,
    generar_con_reintentos,
    ERRORES_AUTENTICACION,
    ERRORES_TEMPORALES,
    ERRORES_PROVEEDOR,
)

from schemas import ChatMessage, GenerationParams


async def main():

    # Crear el cliente y controlar errores de configuración
    try:
        cliente = crear_cliente()

    except ValueError as error:
        print(f"❌ Error de configuración: {error}")
        return

    # Definir los mensajes de la conversación
    mensajes = [
        ChatMessage(
            role="system",
            content=(
                "Sos un profesor de física. "
                "Explica los conceptos de forma clara y sencilla, "
                "con un máximo de 60 palabras."
            )
        ),
        ChatMessage(
            role="user",
            content="¿Qué es la entropía?"
        ),
    ]

    # Configurar los parámetros de generación
    params = GenerationParams(max_tokens=1000)

    # MODO 1: Respuesta completa con reintentos
    print("=== MODO NORMAL ===")

    respuesta = await generar_con_reintentos(
        cliente,
        mensajes,
        params
    )

    # Finalizar si no se obtiene una respuesta
    if respuesta is None:
        print("No se ha podido obtener una respuesta.")
        return

    print(f"[{respuesta.provider}] {respuesta.content}")

    # MODO 2: Respuesta progresiva
    print("\n=== MODO STREAMING ===")

    try:
        async with asyncio.timeout(30):

            async for pedazo in cliente.stream(mensajes, params):
                print(pedazo, end="", flush=True)

        print()

    except ERRORES_AUTENTICACION:

        print("\n❌ Error de autenticación. Revisa tu clave API.")

    except ERRORES_TEMPORALES:

        print("\n⚠️ Error temporal durante el streaming.")

    except ERRORES_PROVEEDOR as error:

        print(
            f"\n❌ Error durante el streaming: "
            f"{type(error).__name__}"
        )


# Punto de entrada del programa
if __name__ == "__main__":
    asyncio.run(main())