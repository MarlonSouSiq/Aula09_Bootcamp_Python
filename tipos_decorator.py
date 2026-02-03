import time

def medir_tempo(func):
    def wrapper(*args, **kwargs):
        inicio = time.time()               # marca o tempo antes da função
        resultado = func(*args, **kwargs)  # executa a função original
        fim = time.time()                  # marca o tempo depois da função
        tempo_total = fim - inicio         # calcula o tempo gasto
        print(f"Tempo de execução: {tempo_total:.6f} segundos")
        return resultado                   # devolve o resultado da função
    return wrapper