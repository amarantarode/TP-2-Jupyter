#1
def cant_lineas(texto):
    # .splitlines() corta el texto cada vez que hay un salto de línea
    lineas = texto.splitlines()
    return len(lineas)

# 2
# Usamos split() para que separe por cualquier espacio en blanco
def cant_palabras(texto):
    palabras = texto.split()
    return len(palabras)

# 3
def promedio_pl (texto):
    p = cant_palabras(texto)
    l = cant_lineas(texto)
    prom = p / l
    return prom

#4
def lineas_mayores (texto):
    resultado = []
    promedio = promedio_pl(texto)
    lista_lineas = texto.splitlines()     #tipo de dato: lista de cadena de caracteres
    for i in lista_lineas:
        if len(i.split()) > promedio:
            resultado.append(i)
    return resultado


