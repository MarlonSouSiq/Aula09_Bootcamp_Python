from tenacity import retry, stop_after_attempt, wait_fixed
from random import randint

@retry(stop=stop_after_attempt(5), wait=wait_fixed(2))
def conectar_servidor():
    print("Tentando conectar...")
    
    # Simula falha aleatória
    if randint(1, 3) != 1:
        raise Exception("Falha na conexão")
    
    print("Conectado com sucesso!")
    return "OK"

conectar_servidor()