'''
leer_entero:
Solicita un número entero mostrando el rango permitido. 
Captura ValueError mediante try-except si la entrada contiene caracteres no numéricos o espacios vacíos. 
Insiste en bucle hasta que el usuario introduzca un entero dentro de [minimo, maximo].
'''

def leer_entero(mensaje: str, minimo: int, maximo: int) -> int:
    # TODO En teoria deberia funcionar, aunque por alguna razon no pasa los tests. 
    print("Tienes q introducir un numero entre:" , minimo, "y", maximo)
    numero = 0

    while numero not in (minimo, maximo):
        try:
            numero = int(input(mensaje))
        except ValueError:
            print("no puedes poner ni caracteres no numericos ni espacios vacios")
    
    return numero
'''
leer_texto:
Lee una cadena limpiando espacios externos (.strip()) y pasándola a minúsculas (.lower()). 
Si permitir_vacio es False, repite la petición si la cadena queda vacía. 
Si se proporciona opciones_validas (ej: ["norte", "sur"]), verifica que pertenezca a la lista.
'''

def leer_texto(mensaje: str, opciones_validas: list = None, permitir_vacio: bool = False) -> str:
    pass

'''
tirar_dados:
Simula el lanzamiento de dados devolviendo la suma total.
 - Si valor_forzado no es None, devuelve directamente dicho valor (facilita pruebas deterministas).
 - Si caras < 2, asegura al menos 2 caras. Si cantidad <= 0, devuelve 0.
'''

def tirar_dados(caras: int = 6, cantidad: int = 1, valor_forzado: int = None) -> int:
    pass

'''
comprobar_probabilidad:
Determina si un evento con probabilidad porcentaje (0 a 100) ocurre.
 - Si porcentaje <= 0 retorna False; si porcentaje >= 100 retorna True.
 - Si valor_azar no es None, se utiliza dicho entero (entre 1 y 100) en lugar de llamar a random.randint(1, 100). Retorna True si valor_azar <= porcentaje.
'''

def comprobar_probabilidad(porcentaje: int, valor_azar: int = None) -> bool:
    pass