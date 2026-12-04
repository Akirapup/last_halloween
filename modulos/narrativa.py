"""
Grafo de exploración con al menos 6 estancias: "vestibulo", "biblioteca", "botica", "sotano", "capilla", "desvan_ritual".
Cada avance entre salas incrementa jugador["turno"] += 1.
"""

"""
Evalúa el desenlace y retorna (codigo_final, descripcion) según prioridad:

    "colapso_fisico": Si jugador["vida"] <= 0.
    "locura_eterna": Si jugador["vida"] > 0 pero jugador["cordura"] <= 0.
    "pacto_sombrio": Si pacto_aceptado es True.
    "victoria_legendaria": Vivo, escapo_con_exito == True, reliquias >= 2, y tanto vida como cordura son ≥ 50 .
    "victoria_agonica": Vivo, escapó con al menos 1 reliquia, pero vida o cordura < 50 .
    "huida_cobarde": Vivo, escapó sin ninguna reliquia (reliquias == 0).
    "atrapado_en_la_niebla": Si turno > 12 o no logró escapar.
"""


def determinar_final(jugador: dict, escapo_con_exito: bool, pacto_aceptado: bool = False) -> tuple:
    codigo_final = ""
    descripcion = ""
    desenlace = (codigo_final, descripcion)
    vida_jugador = jugador["vida"]
    cordura_jugador = jugador["cordura"]
    reliquias = jugador["reliquias"]

    if vida_jugador <= 0:
        codigo_final = "colapso_fisico"
        descripcion = "moriste entre terrible sufrimiento"
    elif vida_jugador > 0 and cordura_jugador <= 0:
        codigo_final = "locura_eterna"
        descripcion = "has caido en la locura"
    elif pacto_aceptado == True:
        codigo_final = "pacto_sombrio"
        descripcion = "aceptaste el pacto sombrio"
    elif vida_jugador >= 50 and escapo_con_exito == True and reliquias >= 2 and cordura_jugador >= 50:
        codigo_final = "victoria_legendaria"
        descripcion = "has ganado de manera legendaria"
    elif vida_jugador > 0 and reliquias >= 1 and vida_jugador < 50 or cordura_jugador < 50:
        codigo_final = "victoria_agonica"
        descripcion = "has ganado...pero a q precio?"
    elif vida_jugador > 0 and escapo_con_exito == True and reliquias == 0:
        codigo_final = "huida_cobarde"
        descripcion = "has huido de forma cobarde 7-7"
    elif jugador["turno"] > 12 or escapo_con_exito == False:
        codigo_final = "atrapado_en_la_niebla"
        descripcion = "quedaste atrapada en la niebla..."
    else:
        codigo_final = "sigue"
        descripcion = "sigue"

    desenlace = (codigo_final, descripcion)

    return desenlace


def escena_vestibulo(jugador: dict):
    print(jugador["turno"])
    jugador["habitacion_actual"] = "biblioteca"
    print(jugador["habitacion_actual"])
    msg = input("donde quieres ir?: ")

    if msg == "sotano":
        print("no puedes ir al sotano desde el vestibulo")
        msg = input("donde quieres ir?: ")
    elif msg == "desvan_ritual":
        print("no puedes ir al sotano desde el vestibulo")
        msg = input("donde quieres ir?: ")
    elif msg == "biblioteca":
        jugador["habitacion_actual"] = "biblioteca"
        jugador["turno"] += 1
    elif msg == "botica":
        jugador["habitacion_actual"] = "botica"
        jugador["turno"] += 1


def escena_biblioteca(jugador: dict):
    msg = input("donde quieres ir?: ")
    if msg == "sotano":
        print("no puedes ir al sotano desde el vestibulo")
        msg = input("donde quieres ir?: ")
    elif msg == "desvan_ritual":
        print("no puedes ir al sotano desde el vestibulo")
        msg = input("donde quieres ir?: ")
    elif msg == "biblioteca":
        jugador["habitacion_actual"] = "biblioteca"
        jugador["turno"] += 1
    elif msg == "botica":
        jugador["habitacion_actual"] = "botica"
        jugador["turno"] += 1


def escena_botica(jugador: dict):
    pass


def escena_sotano(jugador: dict):
    pass


def escena_capilla(jugado: dict):
    pass


def escena_desvan_ritual(jugador: dict):
    pass

#funcion para cambiar de escena
def cambiar_escena():
    pass

