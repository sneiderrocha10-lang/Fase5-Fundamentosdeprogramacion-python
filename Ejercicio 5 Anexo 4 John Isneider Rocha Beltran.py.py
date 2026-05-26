# Nombre de estudiante: John Isneider Rocha Beltran
# Grupo:962
# Programa: Ingenieria Electrónica
# codigo de fuente: autoria propia

# procesa una fila de la matriz a la vez
def procesar_jornada_trabajador(datos_persona):
    limite_horas = 40
    
    # Separamos el nombre (posición 0)
    nombre = datos_persona[0]
    
    # Sumamos los 5 días de forma directa y manual (posiciones 1 al 5)
    total_horas = datos_persona[1] + datos_persona[2] + datos_persona[3] + datos_persona[4] + datos_persona[5]
    
    # Revisamos si se pasó de las 40 horas estándar
    if total_horas > limite_horas:
        jornada = "Sobretiempo"
    else:
        jornada = "Horario Estándar"
        
    # Mostramos los resultados de esta persona en la pantalla
    print("Nombre del trabajador:", nombre)
    print("Total de horas en la semana:", total_horas)
    print("Clasificación de la jornada:", jornada)
    print("-" * 45)


# --- Bloque Principal del Programa ---
if __name__ == "__main__":
    # Creamos la matriz con las 4 personas (Nombre, L, M, Mi, J, V)
    matriz_trabajo = [
        ["Pedro Gómez", 8, 8, 9, 8, 8],       # Persona 1
        ["Andrea Ruiz", 8, 8, 8, 8, 7],      # Persona 2
        ["Carlos Marín", 9, 9, 10, 8, 9],    # Persona 3cla
        ["Luisa Torres", 8, 8, 8, 8, 8]      # Persona 4
    ]
    
    print("REPORTE GENERAL DE JORNADAS LABORALES")
    print("=" * 45)
    
    # Llamamos a la función para cada persona por separado de forma lineal
    # Tal como se muestra en el orden de arriba a abajo del diagrama de flujo
    procesar_jornada_trabajador(matriz_trabajo[0])
    procesar_jornada_trabajador(matriz_trabajo[1])
    procesar_jornada_trabajador(matriz_trabajo[2])
    procesar_jornada_trabajador(matriz_trabajo[3])