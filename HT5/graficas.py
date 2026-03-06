# graficas.py

import matplotlib.pyplot as plt
from simulacion_ht5 import simular

procesos_lista = [25, 50, 100, 150, 200]
intervalos = [10, 5, 1]

def graficar_base():

    for intervalo in intervalos:
        promedios = []

        for n in procesos_lista:
            promedio, _ = simular(n, intervalo=intervalo)
            promedios.append(promedio)

        plt.plot(procesos_lista, promedios, label=f"Intervalo {intervalo}")

    plt.xlabel("Número de Procesos")
    plt.ylabel("Tiempo Promedio")
    plt.title("Procesos vs Tiempo Promedio")
    plt.legend()
    plt.grid()
    plt.show()


def graficar_mejoras():

    configuraciones = {
        "RAM 200": {"ram_cap": 200},
        "CPU rápido": {"instrucciones_ciclo": 6},
        "2 CPUs": {"cpu_cap": 2}
    }

    for nombre, config in configuraciones.items():
        promedios = []

        for n in procesos_lista:
            promedio, _ = simular(n, intervalo=1, **config)
            promedios.append(promedio)

        plt.plot(procesos_lista, promedios, label=nombre)

    plt.xlabel("Número de Procesos")
    plt.ylabel("Tiempo Promedio")
    plt.title("Mejoras del Sistema (Intervalo = 1)")
    plt.legend()
    plt.grid()
    plt.show()


if __name__ == "__main__":
    graficar_base()
    graficar_mejoras()