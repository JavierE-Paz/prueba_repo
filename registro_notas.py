#Autor: Javier 
# 5 de agosto


flag = True 
notas = []

def promedio():
    suma = sum(notas)
    prome = suma /len(notas)
    print ("promedio notas: " ,prome)



while flag == True:
    nota = int(input("Ingresa una nota (o -1 para terminar): "))
    if 0 <= nota <= 100:
        notas.append(nota)
    elif nota == -1 and len(notas)!= 0:
        print("notas ingresadas: ", notas)
        promedio()
        flag = False
    else:
        print("valor fuera de rango")

#Hola






