def contar_titulos_recientes_y_populares(matriz_videoteca, umbral_calificacion, anio_limite):
    """
    Función que cuenta cuántos títulos cumplen simultáneamente con los criterios:
    1. Calificación mayor o igual al umbral dado.
    2. Año de lanzamiento posterior o igual al año límite.
    """
    contador = 0
    
    print("\n--- Analizando catálogo de la videoteca ---")
    for pelicula in matriz_videoteca:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]
        
        # Lógica de Negocio: Validar ambas condiciones (Y)
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            print(f"✔️ Cumple: '{titulo}' ({anio}) - Calificación: {calificacion} - Género: {genero}")
            contador += 1
        else:
            print(f"❌ No cumple: '{titulo}' ({anio}) - Calificación: {calificacion}")
            
    return contador


# === PROGRAMA PRINCIPAL ===

# 1. Creación de la matriz con 7 títulos [Título, Año de Lanzamiento, Calificación (1-10), Género]
videoteca = [
    ["Inception", 2010, 8.8, "Ciencia Ficción"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
    ["Spider-Man: No Way Home", 2021, 8.2, "Acción"],
    ["Parasite", 2019, 8.5, "Drama"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Dune: Part Two", 2024, 8.8, "Ciencia Ficción"],
    ["Everything Everywhere All at Once", 2022, 7.9, "Aventura"]
]

# 2. Definición de los umbrales (Criterios de búsqueda)
umbral_calificacion_usuario = 8.5
anio_limite_usuario = 2015

print(f"Criterios de búsqueda: Calificación >= {umbral_calificacion_usuario} Y Año >= {anio_limite_usuario}")

# 3. Llamado al módulo (función)
total_coincidencias = contar_titulos_recientes_y_populares(
    videoteca, 
    umbral_calificacion_usuario, 
    anio_limite_usuario
)

# 4. Salida del resultado
print("\n--- RESULTADO FINAL ---")
print(f"El conteo total de títulos que cumplen con ambos criterios es: {total_coincidencias}")