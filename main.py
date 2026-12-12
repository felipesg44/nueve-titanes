from colorama import init
from dibujo import mostrar_despedida
from funciones import aprueba, asignar_portador, calcular_promedio, crear_titanes, registrar_nota


def mostrar_menu():
    print()
    print("===== EL PODER DE LOS NUEVE =====")
    print("1. Ver los Nueve Titanes")
    print("2. Asignar portador")
    print("3. Registrar nota de batalla")
    print("4. Ver promedio")
    print("5. Salir")


def ver_titanes(titanes):
    for numero, titan in titanes.items():
        portador = titan["portador"]
        if portador == "":
            portador = "sin portador"
        print(f"{numero}. {titan['nombre']} - {portador}")


def pedir_titan(titanes):
    ver_titanes(titanes)
    numero = input("Número del titán: ").strip()
    if numero not in titanes:
        print("Ese titán no existe.")
        return None
    return numero


def pedir_nota():
    while True:
        try:
            nota = float(input("Nota de la batalla (1 a 10): "))
            if nota >= 1 and nota <= 10:
                return nota
            print("La nota debe estar entre 1 y 10.")
        except ValueError:
            print("Escribe un número, por ejemplo 8.5")


def opcion_asignar(titanes):
    numero = pedir_titan(titanes)
    if numero is None:
        return
    if titanes[numero]["portador"] != "":
        print("Ese titán ya tiene portador.")
        return

    nombre = input("Nombre del portador: ").strip()
    if nombre == "":
        print("El nombre no puede estar vacío.")
        return

    asignar_portador(titanes, numero, nombre)
    print(f"{nombre} heredó el {titanes[numero]['nombre']}.")


def opcion_nota(titanes):
    numero = pedir_titan(titanes)
    if numero is None:
        return
    if titanes[numero]["portador"] == "":
        print("Primero asígnale un portador a ese titán.")
        return

    nota = pedir_nota()
    registrar_nota(titanes, numero, nota)
    print("Nota registrada.")


def opcion_promedio(titanes):
    numero = pedir_titan(titanes)
    if numero is None:
        return

    titan = titanes[numero]
    if len(titan["notas"]) == 0:
        print("Ese titán todavía no tiene notas.")
        return

    promedio = calcular_promedio(titan["notas"])
    print(f"Portador: {titan['portador']}")
    print(f"Notas: {titan['notas']}")
    print(f"Promedio: {promedio:.2f}")

    if aprueba(promedio):
        print("APRUEBA: es digno del poder del titán.")
    else:
        print("NO APRUEBA: pierde el control del titán.")


def main():
    init()
    titanes = crear_titanes()
    opcion = ""

    while opcion != "5":
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            ver_titanes(titanes)
        elif opcion == "2":
            opcion_asignar(titanes)
        elif opcion == "3":
            opcion_nota(titanes)
        elif opcion == "4":
            opcion_promedio(titanes)
        elif opcion == "5":
            mostrar_despedida()
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()