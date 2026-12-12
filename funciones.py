def crear_titanes():
    titanes = {
        "1": {"nombre": "Titán Fundador", "portador": "", "notas": []},
        "2": {"nombre": "Titán de Ataque", "portador": "", "notas": []},
        "3": {"nombre": "Titán Colosal", "portador": "", "notas": []},
        "4": {"nombre": "Titán Acorazado", "portador": "", "notas": []},
        "5": {"nombre": "Titán Hembra", "portador": "", "notas": []},
        "6": {"nombre": "Titán Bestia", "portador": "", "notas": []},
        "7": {"nombre": "Titán Mandíbula", "portador": "", "notas": []},
        "8": {"nombre": "Titán Carguero", "portador": "", "notas": []},
        "9": {"nombre": "Titán Martillo de Guerra", "portador": "", "notas": []},
    }
    return titanes


def asignar_portador(titanes, numero, nombre):
    titanes[numero]["portador"] = nombre


def registrar_nota(titanes, numero, nota):
    titanes[numero]["notas"].append(nota)


def calcular_promedio(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas)


def aprueba(promedio):
    return promedio >= 6.0
