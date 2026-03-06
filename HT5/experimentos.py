# experimentos.py

from simulacion_ht5 import simular

procesos_lista = [25, 50, 100, 150, 200]
intervalos = [10, 5, 1]

def correr_experimentos():

    resultados = {}

    for intervalo in intervalos:
        print(f"\n===== Intervalo {intervalo} =====")
        promedios = []

        for n in procesos_lista:
            promedio, desviacion = simular(n, intervalo=intervalo)

            print(f"Procesos: {n}")
            print(f"Promedio: {promedio:.2f}")
            print(f"Desviación: {desviacion:.2f}\n")

            promedios.append(promedio)

        resultados[intervalo] = promedios

    return resultados


def mejoras():
    print("\n===== Pruebvas de mejora =====")

    for n in procesos_lista:
        print(f"\nProcesos: {n}")

        # RAM 200
        p1, _ = simular(n, intervalo=1, ram_cap=200)
        print(f"RAM 200 → {p1:.2f}")

        # CPU más rápido
        p2, _ = simular(n, intervalo=1, instrucciones_ciclo=6)
        print(f"CPU rápido → {p2:.2f}")

        # 2 CPUs
        p3, _ = simular(n, intervalo=1, cpu_cap=2)
        print(f"2 CPUs → {p3:.2f}")


if __name__ == "__main__":
    correr_experimentos()
    mejoras()