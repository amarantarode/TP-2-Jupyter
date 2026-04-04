"""Simule una competencia de cocina donde 5 participantes son evaluados por 3
jueces en cada ronda. Cada juez otorga un puntaje del 1 al 10. El puntaje de la
ronda es la suma de los tres jueces.
Dado el conjunto de rondas rounds:

Imprima la tabla de posiciones luego de cada ronda para ver la progresión de
la competencia.
Cada ronda debe indicar quién fue el ganador (mayor puntaje en la ronda).
La cantidad de rondas ganadas se debe contabilizar.
Se debe imprimir la tabla final con: puntaje total acumulado, cantidad de
rondas ganadas, mejor puntaje en una ronda, y promedio por ronda. La tabla
debe estar en orden decreciente por puntaje total.
"""
rounds = [
{
'theme': 'Entrada',
'scores': {
'Valentina': {'judge_1': 8, 'judge_2': 7,
'judge_3': 9},
'Mateo': {'judge_1': 7, 'judge_2': 8,
'judge_3': 7},
'Camila': {'judge_1': 9, 'judge_2': 9,
'judge_3': 8},
'Santiago': {'judge_1': 6, 'judge_2': 7,
'judge_3': 6},
'Lucía': {'judge_1': 8, 'judge_2': 8,
'judge_3': 8},
}
},
{
'theme': 'Plato principal',
'scores': {
'Valentina': {'judge_1': 9, 'judge_2': 9,
'judge_3': 8},
'Mateo': {'judge_1': 8, 'judge_2': 7,
'judge_3': 9},
'Camila': {'judge_1': 7, 'judge_2': 6,
'judge_3': 7},
'Santiago': {'judge_1': 9, 'judge_2': 8,
'judge_3': 8},
'Lucía': {'judge_1': 7, 'judge_2': 8,
'judge_3': 7},
}
},
{
'theme': 'Postre',
'scores': {
'Valentina': {'judge_1': 7, 'judge_2': 8,
'judge_3': 7},
'Mateo': {'judge_1': 9, 'judge_2': 9,
'judge_3': 8},
'Camila': {'judge_1': 8, 'judge_2': 7,
'judge_3': 9},
'Santiago': {'judge_1': 7, 'judge_2': 7,
'judge_3': 6},
'Lucía': {'judge_1': 9, 'judge_2': 9,
'judge_3': 9},
}
},
{
'theme': 'Cocina internacional',
'scores': {
'Valentina': {'judge_1': 8, 'judge_2': 9,
'judge_3': 9},
'Mateo': {'judge_1': 7, 'judge_2': 6,
'judge_3': 7},
'Camila': {'judge_1': 9, 'judge_2': 8,
'judge_3': 8},
'Santiago': {'judge_1': 8, 'judge_2': 9,
'judge_3': 7},
'Lucía': {'judge_1': 7, 'judge_2': 7,
'judge_3': 8},
}
},
{
'theme': 'Final libre',
'scores': {
'Valentina': {'judge_1': 9, 'judge_2': 8,
'judge_3': 9},
'Mateo': {'judge_1': 8, 'judge_2': 9,
'judge_3': 8},
'Camila': {'judge_1': 7, 'judge_2': 7,
'judge_3': 7},
'Santiago': {'judge_1': 9, 'judge_2': 9,
'judge_3': 9},
'Lucía': {'judge_1': 8, 'judge_2': 8,
'judge_3': 7},
}
}
]


def inspeccionar_rondas(rondas):
    pos = 0
    for i in rondas:       #hay 1 elemento i por ronda, i es un diccionario.
        pos += 1
        #winner = get_ganador(i)       #winner es un string
        #print(f'Ronda {pos} - {i['theme']}:/n Ganador: {winner} ({get_puntaje(winner)}pts)')







# src/competencia.py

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