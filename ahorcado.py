import random

palabras = ["queso", "ajonjoli", "elote", "pitacoche", "tina", "gancho"]
secreta =  random.choice(palabras)
cadena = "-" * len(secreta)
print("Bienvenidos al juego del ahorcado")
intentos = 0
while True:
    print(cadena)
    letra = input("Dame una letra :")
    if letra in secreta:
        for i in range(len(secreta)):
            if secreta[i] == letra:
                cadena = cadena[:i] + letra + cadena[i+1:]
    else:
        intentos += 1
        if intentos == 1:
            print("No es te restan 2 intentos")
        elif intentos == 2:
            print("Intenta otra vez te resta 1 intento")
            
        elif intentos == 3:
        
            
            print(f"Lo siento has perdido la palabra es: {secreta}")
            break
    if cadena == secreta:
        print(f"¡Felicidades has ganado el juego! la palabra secreta era: {secreta}")
        break









                        
