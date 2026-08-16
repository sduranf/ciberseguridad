#!/usr/bin/env python3
"""
Cifrado Cesar - Taller 1 de Ciberseguridad (SI3006)
Universidad EAFIT

Permite cifrar y descifrar texto con el metodo de sustitucion Cesar,
escogiendo libremente la llave numerica (desplazamiento).

Uso por linea de comandos:
    python3 cesar.py cifrar    -k 3  -t "Hola Mundo"
    python3 cesar.py descifrar -k 3  -t "Krod Pxqgr"
    python3 cesar.py fuerzabruta -t "Krod Pxqgr"

Sin argumentos entra en modo interactivo (menu).
"""

import argparse
import string

ALFABETO = string.ascii_lowercase   # 26 letras: a-z
N = len(ALFABETO)                   # tamano del alfabeto


def cesar(texto: str, llave: int, descifrar: bool = False) -> str:
    """
    Aplica el cifrado Cesar sobre 'texto' con la 'llave' indicada.

    Formula:  C = (P + k) mod 26      (cifrar)
              P = (C - k) mod 26      (descifrar)

    - Conserva mayusculas y minusculas.
    - Los caracteres que no son letras (espacios, numeros, signos) no se alteran.
    - La llave se normaliza con modulo 26, por lo que admite llaves negativas
      o mayores que 26 (ej. k=29 equivale a k=3).
    """
    k = llave % N
    if descifrar:
        k = -k

    resultado = []
    for ch in texto:
        if ch.isalpha() and ch.lower() in ALFABETO:
            base = ord('A') if ch.isupper() else ord('a')
            nuevo = chr((ord(ch) - base + k) % N + base)
            resultado.append(nuevo)
        else:
            resultado.append(ch)   # se deja igual
    return "".join(resultado)


def cifrar(texto: str, llave: int) -> str:
    return cesar(texto, llave, descifrar=False)


def descifrar(texto: str, llave: int) -> str:
    return cesar(texto, llave, descifrar=True)


def fuerza_bruta(texto: str) -> None:
    """
    Criptoanalisis: prueba las 25 llaves posibles.
    Demuestra por que el Cesar NO es un cifrado seguro:
    el espacio de llaves es tan pequeno que se recorre completo al instante.
    """
    print(f"\nTexto cifrado: {texto}")
    print("-" * 50)
    for k in range(1, N):
        print(f"  k = {k:2d} -> {descifrar(texto, k)}")
    print("-" * 50)


def pedir_llave() -> int:
    while True:
        try:
            return int(input("Ingrese la llave numerica (entero): "))
        except ValueError:
            print("  [!] La llave debe ser un numero entero.")


def menu() -> None:
    opciones = {
        "1": "Cifrar un mensaje",
        "2": "Descifrar un mensaje",
        "3": "Descifrar por fuerza bruta (sin llave)",
        "4": "Salir",
    }
    while True:
        print("\n===== CIFRADO CESAR =====")
        for k, v in opciones.items():
            print(f"  {k}. {v}")
        op = input("Seleccione una opcion: ").strip()

        if op == "1":
            texto = input("Texto en claro: ")
            print(f"\n>> Texto cifrado: {cifrar(texto, pedir_llave())}")
        elif op == "2":
            texto = input("Texto cifrado: ")
            print(f"\n>> Texto descifrado: {descifrar(texto, pedir_llave())}")
        elif op == "3":
            fuerza_bruta(input("Texto cifrado: "))
        elif op == "4":
            print("Saliendo...")
            break
        else:
            print("  [!] Opcion no valida.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Cifrado y descifrado Cesar.")
    parser.add_argument("modo", nargs="?",
                        choices=["cifrar", "descifrar", "fuerzabruta"],
                        help="operacion a realizar")
    parser.add_argument("-t", "--texto", help="texto de entrada")
    parser.add_argument("-k", "--llave", type=int, help="llave numerica")
    args = parser.parse_args()

    if args.modo is None:
        menu()
        return

    if args.texto is None:
        parser.error("debe indicar el texto con -t")

    if args.modo == "fuerzabruta":
        fuerza_bruta(args.texto)
    elif args.llave is None:
        parser.error("debe indicar la llave con -k")
    elif args.modo == "cifrar":
        print(cifrar(args.texto, args.llave))
    else:
        print(descifrar(args.texto, args.llave))


if __name__ == "__main__":
    main()
