import random
import os
from refranes import REFRANES

DIBUJOS = [
    """
       -----
       |   |
           |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
           |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========""",
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========""",
]

MAX_ERRORES = len(DIBUJOS) - 1


def limpiar_pantalla():
    os.system("cls" if os.name == "nt" else "clear")


def normalizar(texto):
    sustituciones = {
        "á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u",
        "ü": "u", "ñ": "n",
    }
    return "".join(sustituciones.get(c, c) for c in texto.lower())


def mostrar_estado(refran, letras_usadas, errores, pista_dada):
    print(DIBUJOS[errores])
    print(f"\n  Errores: {errores}/{MAX_ERRORES}")
    print(f"  Letras usadas: {', '.join(sorted(letras_usadas)) or '-'}")
    if pista_dada:
        print(f"  Pista: es un refrán en español")
    print()
    refran_norm = normalizar(refran)
    mostrar = []
    for original, norm in zip(refran, refran_norm):
        if original == " ":
            mostrar.append("  ")
        elif norm in letras_usadas:
            mostrar.append(original)
        else:
            mostrar.append("_")
    print("  " + " ".join(mostrar))
    print()


def esta_completo(refran, letras_usadas):
    return all(
        c == " " or normalizar(c) in letras_usadas
        for c in refran
    )


def jugar():
    refran = random.choice(REFRANES)
    letras_usadas = set()
    errores = 0
    pista_dada = False

    while True:
        limpiar_pantalla()
        print("=" * 45)
        print("   AHORCADO — ADIVINA EL REFRÁN")
        print("=" * 45)
        mostrar_estado(refran, letras_usadas, errores, pista_dada)

        if esta_completo(refran, letras_usadas):
            print(f"  ¡Enhorabuena! Adivinaste: \"{refran}\"")
            break

        if errores >= MAX_ERRORES:
            print(f"  ¡Has perdido! El refrán era: \"{refran}\"")
            break

        entrada = input("  Introduce una letra (o '?' para pista): ").strip().lower()

        if entrada == "?":
            pista_dada = True
            continue

        if len(entrada) != 1 or not entrada.isalpha():
            print("  Por favor, introduce solo una letra.")
            input("  Pulsa Enter para continuar...")
            continue

        letra = normalizar(entrada)

        if letra in letras_usadas:
            print("  Ya usaste esa letra.")
            input("  Pulsa Enter para continuar...")
            continue

        letras_usadas.add(letra)

        if letra not in normalizar(refran):
            errores += 1
            print(f"  La letra '{entrada}' no está en el refrán.")
            input("  Pulsa Enter para continuar...")
        else:
            print(f"  ¡Bien! La letra '{entrada}' está en el refrán.")
            input("  Pulsa Enter para continuar...")


def main():
    while True:
        limpiar_pantalla()
        print("=" * 45)
        print("   AHORCADO — ADIVINA EL REFRÁN")
        print("=" * 45)
        print("\n  Adivina el refrán letra a letra.")
        print(f"  Tienes {MAX_ERRORES} intentos fallidos.\n")
        print("  [1] Jugar")
        print("  [2] Salir\n")
        opcion = input("  Elige una opción: ").strip()

        if opcion == "1":
            jugar()
            input("\n  Pulsa Enter para volver al menú...")
        elif opcion == "2":
            print("\n  ¡Hasta pronto!\n")
            break
        else:
            print("  Opción no válida.")
            input("  Pulsa Enter para continuar...")


if __name__ == "__main__":
    main()
