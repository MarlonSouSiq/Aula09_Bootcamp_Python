from loguru import logger

# def soma(x,y):
#     print(x)
#     print(y)
#     print(x+y)
#     return x+y

# print(soma(2,3))

logger.add("meu_log.log")

def soma(x,y):
    try:
        soma=x+y
        logger.info(f' Voce digitou correto')
        return soma
    except:
        logger.critical("Tem que digitar valores corretos")
        return x+y


soma(2,3)
soma(2,3)
soma(2,"3")