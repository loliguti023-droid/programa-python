# -----------------------------------------
# Nombre del estudiante: Natalia Gallardo Ponare
# Grupo: 213022_965
# Programa: Ingieneria de sistemas
# Código Fuente: Autoria propia
# Matriz de videoteca

videoteca = [
    ["Avatar", 2009, 8.5, "Ciencia ficción"],
    ["Intensamente", 2015, 8.1, "Animación"],
    ["Duna", 2021, 8.2, "Ciencia ficción"],
    ["Encanto", 2021, 7.8, "Animación"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Barbie", 2023, 7.5, "Comedia"],
    ["Mario Bros", 2023, 7.2, "Animación"]
]

# Función para contar títulos

def contar_titulos(videos, calificacion_minima, anio_limite):

    contador = 0

    for titulo in videos:

        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Parámetros

calificacion_minima = 8
anio_limite = 2020

# Resultado

resultado = contar_titulos(
    videoteca,
    calificacion_minima,
    anio_limite
)

print("Cantidad total de títulos que cumplen:", resultado)
