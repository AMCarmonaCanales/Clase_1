print("ingresa tu frase")
frase = input("")
lista = frase.split()
print(lista)

for continua in lista:
    print(continua.upper())

print("¿Qué palabra quieres contar en la frase?:")
palabra = input("")
cant = frase.count(palabra)
print(f"La palabra {palabra} aparece {cant} veces")

print("que palabra quieres remplazar")
remplazar = input()
print("¿Por cuál palabra la quieres reemplazar?:") 
remplazo = input()
print("Frase modificada:")
modificacion =frase.replace(remplazar, remplazo)
print(modificacion)
print(22222)