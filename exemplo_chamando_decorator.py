from tipos_decorator import medir_tempo

@medir_tempo
def soma(x,y):
    return x+y

print(soma(5,10))
