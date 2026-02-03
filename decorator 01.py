def meu_decorator(func):
    def wrapper(x, y):   # wrapper , função interna executada no lugar da fução original. embrulha
        print("Executando a função...")
        resultado = func(x, y)  # func: chama função original
        print(f"Resultado: {resultado}")
        return resultado
    return wrapper

@meu_decorator
def soma(x, y):
    return x + y


print(soma(2,9))