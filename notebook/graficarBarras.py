import matplotlib.pyplot as plt
'''Encargada de generar las graficas de barras para análisis visual de datos'''
def generarBarra(tablaOrdenada, columnaX, columnaY, titulo):

    colores = ['#FF5733', '#33FF57', '#3357FF', '#F333FF', '#33FFF5'];

    agrupacionDatos=tablaOrdenada.groupby(columnaX)[columnaY].sum()
    plt.figure(figsize=(10,5))
    plt.bar(agrupacionDatos.index,agrupacionDatos.values, color=colores)
    plt.title(titulo)
    plt.xlabel(columnaX)
    plt.ylabel(columnaY)
    plt.show()
