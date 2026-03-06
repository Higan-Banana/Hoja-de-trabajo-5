import simpy
import random
import statistics
import matplotlib.pyplot as plt
import numpy as np

# PARAMETROS BASE
RANDOM_SEED = 42
RAM_CAPACITY = 100
CPU_CAPACITY = 1
INSTRUCCIONES_POR_CICLO = 3
INTERVALO_LLEGADA = 10

random.seed(RANDOM_SEED)

# PROCESO
def proceso(env, name, ram, cpu, tiempos):
    tiempo_inicio = env.now
    
    memoria_necesaria = random.randint(1, 10)
    instrucciones = random.randint(1, 10)

    # Solicita la RAM
    yield ram.get(memoria_necesaria)

    while instrucciones > 0:
        with cpu.request() as req:
            yield req

            # Ejecutar instrucciones
            ejecutar = min(INSTRUCCIONES_POR_CICLO, instrucciones)
            yield env.timeout(1)
            instrucciones -= ejecutar

        if instrucciones > 0:
            decision = random.randint(1, 21)
            if decision == 1:
                yield env.timeout(1)  
            # Si es 2 o cualquier otro, regresa a ready automáticamente

    # Libera la RAM
    yield ram.put(memoria_necesaria)

    tiempo_fin = env.now
    tiempos.append(tiempo_fin - tiempo_inicio)

# GENERADOR DE PROCESOS
def generador_procesos(env, num_procesos, ram, cpu, intervalo, tiempos):
    for i in range(num_procesos):
        yield env.timeout(random.expovariate(1.0 / intervalo))
        env.process(proceso(env, f"Proceso {i}", ram, cpu, tiempos))

# SIMULACION
def simular(num_procesos, intervalo, ram_cap=100,
            cpu_cap=1, instrucciones_ciclo=3):

    random.seed(RANDOM_SEED)

    env = simpy.Environment()
    ram = simpy.Container(env, init=ram_cap, capacity=ram_cap)
    cpu = simpy.Resource(env, capacity=cpu_cap)

    global INSTRUCCIONES_POR_CICLO
    INSTRUCCIONES_POR_CICLO = instrucciones_ciclo

    tiempos = []

    env.process(generador_procesos(
        env, num_procesos, ram, cpu, intervalo, tiempos
    ))

    env.run()

    promedio = statistics.mean(tiempos)
    desviacion = statistics.stdev(tiempos)

    return promedio, desviacion