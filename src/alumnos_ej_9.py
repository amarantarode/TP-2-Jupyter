students = [
    {"name": " Ana García ", "grade": "8", "status": "aprobado"},
    {"name": "pedro lópez", "grade": "4", "status": "DESAPROBADO"},
    {"name": "MARÍA FERNÁNDEZ", "grade": "10", "status": "Aprobado"},
    {"name": "ana garcía", "grade": "9", "status": "aprobado"},
    {"name": None, "grade": "7", "status": "aprobado"},
    {"name": "Luis Martínez ", "grade": None, "status": "aprobado"},
    {"name": " carlos RUIZ", "grade": "6", "status": "aprobado"},
    {"name": "PEDRO LÓPEZ ", "grade": "3", "status": "desaprobado"},
    {"name": " ", "grade": "5", "status": "aprobado"},
    {"name": "María Fernández", "grade": "7", "status": "APROBADO"},
    {"name": "Sofía Torres", "grade": "9", "status": "Aprobado"},
    {"name": " sofía torres ", "grade": "8", "status": "aprobado"},
    {"name": "Carlos Ruiz", "grade": "6", "status": "APROBADO"},
    {"name": "Roberto Díaz", "grade": "absent", "status": "ausente"},
    {"name": "roberto díaz", "grade": "", "status": "Ausente"},
    {"name": None, "grade": None, "status": None},
    {"name": "Laura Méndez", "grade": "7", "status": "aprobado"},
    {"name": " laura méndez", "grade": "8", "status": "Aprobado"},
    {"name": "GABRIELA RÍOS", "grade": "5", "status": "aprobado"},
    {"name": "gabriela ríos ", "grade": "4", "status": "Desaprobado"},
]

def limpiar_registros(lista_estudiantes):
    # Diccionario para guardar {Nombre: {datos}} y manejar duplicados
    limpios = {}

    for registro in lista_estudiantes:
        nombre = registro.get("name")
        nota_str = registro.get("grade")
        estado = registro.get("status")

        # 1. Validar nombre (no nulo, no vacío)
        if not nombre or not nombre.strip():
            continue
            
        # 2. Validar nota (no nula, no vacía y que sea numérica)
        if not nota_str or not str(nota_str).isdigit():
            continue

        # Normalización de datos (Clase 1: .strip() y .title())
        nombre_norm = nombre.strip().title()
        nota_int = int(nota_str)
        estado_norm = estado.strip().title()

        # 3. Eliminar duplicados quedándose con la nota más alta (Clase 2: Diccionarios)
        if nombre_norm not in limpios or nota_int > limpios[nombre_norm]["grade"]:
            limpios[nombre_norm] = {
                "grade": nota_int,
                "status": estado_norm
            }

    # 4. Ordenar alfabéticamente por nombre (Clase 2: sorted() sobre las llaves)
    listado_final = []
    for nombre in sorted(limpios.keys()):
        listado_final.append({
            "name": nombre,
            "grade": limpios[nombre]["grade"],
            "status": limpios[nombre]["status"]
        })
        
    return listado_final

# Ejecución y Formateo de Salida
alumnos_validos = limpiar_registros(students)

print("Registros limpios de alumnos:")
print(f"{'Nombre':<20} {'Nota':<5} {'Estado'}")
print("-" * 40)

for alumno in alumnos_validos:
    print(f"{alumno['name']:<20} {alumno['grade']:<5} {alumno['status']}")

print("-" * 40)
print(f"Total de alumnos válidos: {len(alumnos_validos)}")