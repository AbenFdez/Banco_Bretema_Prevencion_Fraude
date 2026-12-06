"""
Comprueba, sin enseñar la clave, si este ordenador llega al Eventstream.

Úsalo cuando el simulador falle con un error de conexión, en la misma terminal
que tiene la variable EVENTSTREAM_CONEXION:

    python scripts/comprobar_conexion_eventstream.py

No imprime la cadena de conexión ni el nombre del servidor: solo si cada destino
resuelve su nombre y acepta la conexión. Sirve para distinguir tres casos:

  - No hay internet: fallan todas las líneas.
  - Solo falla el Eventstream: una VPN, un cortafuegos o la red de la oficina
    están cortando el puerto 5671 (AMQP). Prueba con otra red.
  - Todo conecta: el corte fue pasajero. Vuelve a lanzar el simulador.
"""

from __future__ import annotations

import os
import socket
import sys


def probar(nombre: str, servidor: str, puerto: int) -> bool:
    try:
        socket.getaddrinfo(servidor, puerto)
    except OSError as error:
        print(f"{nombre}: NO resuelve el nombre ({error})")
        return False
    try:
        socket.create_connection((servidor, puerto), timeout=8).close()
    except OSError as error:
        print(f"{nombre}: resuelve pero NO conecta ({error})")
        return False
    print(f"{nombre}: conecta")
    return True


def main() -> int:
    conexion = os.environ.get("EVENTSTREAM_CONEXION", "")
    servidor = conexion.split("sb://")[-1].split("/")[0].split(";")[0] if "sb://" in conexion else ""
    print("Variable con la clave:", "sí" if servidor else "NO (esta terminal no tiene EVENTSTREAM_CONEXION)")
    resultados = [
        probar("Internet (github.com:443)", "github.com", 443),
        probar("Fabric (app.fabric.microsoft.com:443)", "app.fabric.microsoft.com", 443),
    ]
    if servidor:
        resultados.append(probar("Eventstream, puerto 5671", servidor, 5671))
        resultados.append(probar("Eventstream, puerto 443", servidor, 443))
    return 0 if servidor and all(resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
