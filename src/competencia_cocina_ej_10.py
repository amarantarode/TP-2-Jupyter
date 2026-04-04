

def calcular_puntaje_ronda(scores_ronda):       #scores_ronda es un diccionario
    #Calcula el total de los 3 jueces para cada cocinero en una ronda.
    puntajes = {}
    for cocinero, jueces in scores_ronda.items():  # .items = [('Valentina', {notas}), ('Mateo', {notas})]
        # Usamos sum() sobre los valores del diccionario de jueces
        puntajes[cocinero] = sum(jueces.values())
        # nombre del cocinero es el key y el valor será la suma de puntajes
    return puntajes   # ej: {'Maria': 24, 'Juan': 19}

def obtener_ganador(puntajes_ronda):
    # Devuelve el nombre del ganador y su puntaje.
    # Usamos max con la función get para encontrar la llave con mayor valor
    ganador = max(puntajes_ronda, key=puntajes_ronda.get)   # key=puntajes_ronda.get busca el puntaje y no el key
    # ganador es string ej: Camila
    return ganador, puntajes_ronda[ganador]

def actualizar_ranking(stats, puntajes_ronda, ganador_ronda):
    #Actualiza las estadísticas acumuladas.
    for cocinero, puntos in puntajes_ronda.items():
        stats[cocinero]['total'] += puntos
      
        
        # Mejor ronda (Clase 2: condicional A if C else B o comparación simple)
        if puntos > stats[cocinero]['mejor']:
            stats[cocinero]['mejor'] = puntos
            
    stats[ganador_ronda]['ganadas'] += 1