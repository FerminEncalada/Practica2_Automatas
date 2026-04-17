"""
APE 002 - Análisis de Estructuras Formales y Clausura de Kleene
Backend: implementación de los 7 algoritmos de la práctica
"""


def generar_cadenas(alfabeto: list, max_len: int) -> list:
    """Genera todas las cadenas sobre Σ hasta longitud max_len."""
    resultado = [""]
    for _ in range(1, max_len + 1):
        nuevas = []
        for cadena in resultado:
            for simbolo in alfabeto:
                nueva = cadena + simbolo
                nuevas.append(nueva)
        for elem in nuevas:
            if elem not in resultado:
                resultado.append(elem)
    return resultado


def pertenece(cadena: str, lenguaje: list) -> bool:
    """Verifica si una cadena pertenece a un lenguaje."""
    for elemento in lenguaje:
        if elemento == cadena:
            return True
    return False


def union(L1: list, L2: list) -> list:
    """Une dos lenguajes sin repetir elementos."""
    resultado = list(L1)
    for elemento in L2:
        if elemento not in resultado:
            resultado.append(elemento)
    return resultado


def concatenacion(L1: list, L2: list) -> list:
    """Construye todas las combinaciones de concatenación entre L1 y L2."""
    resultado = []
    for x in L1:
        for y in L2:
            nueva = x + y
            resultado.append(nueva)
    return resultado


def kleene_star(L: list, max_iter: int) -> list:
    """Construye L* (cero o más repeticiones), incluye ε."""
    resultado = [""]
    actual = [""]
    for _ in range(1, max_iter + 1):
        nuevo = []
        for x in actual:
            for y in L:
                cadena = x + y
                nuevo.append(cadena)
        for elemento in nuevo:
            if elemento not in resultado:
                resultado.append(elemento)
        actual = nuevo
    return resultado


def kleene_plus(L: list, max_iter: int) -> list:
    """Construye L⁺ (una o más repeticiones, sin ε)."""
    ks = kleene_star(L, max_iter)
    resultado = [elem for elem in ks if elem != ""]
    return resultado


def analizar_crecimiento(L: list, iteraciones: int = 5) -> list:
    """Analiza el crecimiento del lenguaje iteración por iteración."""
    datos = []
    for i in range(1, iteraciones + 1):
        resultado = kleene_star(L, i)
        datos.append({"iteracion": i, "cantidad": len(resultado)})
    return datos