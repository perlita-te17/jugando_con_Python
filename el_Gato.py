
import os
tablero = [' '] * 9


jugador_actual = 'X'
jugador1 = 'X'
jugador2 = 'O'


def imprimir_tablero():
    os.system('cls' if os.name == 'nt' else 'clear') 
    print(f" {tablero[0]} | {tablero[1]} | {tablero[2]} ")
    print("---+---+---")
    print(f" {tablero[3]} | {tablero[4]} | {tablero[5]} ")
    print("---+---+---")
    print(f" {tablero[6]} | {tablero[7]} | {tablero[8]} ")


def comprobar_ganador(jugador):
    
    combinaciones_ganadoras = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  
        (0, 3, 6), (1, 4, 7), (2, 5, 8), 
        (0, 4, 8), (2, 4, 6)             
    ]
    
    for combo in combinaciones_ganadoras:
        if tablero[combo[0]] == tablero[combo[1]] == tablero[combo[2]] == jugador:
            return True
    return False


def comprobar_empate():
    return ' ' not in tablero


def cambiar_jugador():
    global jugador_actual
    if jugador_actual == jugador1:
        jugador_actual = jugador2
    else:
        jugador_actual = jugador1


def jugar_gato():
    global jugador_actual
    juego_en_curso = True
    
    while juego_en_curso:
        imprimir_tablero()
        
        
        print(f"\nEs el turno del jugador {jugador_actual}")
        
        
        try:
            posicion = int(input("Elige una posición (1-9): ")) - 1
            
            
            if 0 <= posicion <= 8 and tablero[posicion] == ' ':
                tablero[posicion] = jugador_actual
                
                
                if comprobar_ganador(jugador_actual):
                    imprimir_tablero()
                    print(f"\n¡El jugador {jugador_actual} ha ganado!")
                    juego_en_curso = False
                
                
                elif comprobar_empate():
                    imprimir_tablero()
                    print("\n¡El juego ha terminado en empate!")
                    juego_en_curso = False
                
                
                else:
                    cambiar_jugador()
            else:
                input("Posición inválida o ya ocupada. Presiona Enter para continuar...")
        
        except ValueError:
            input("Entrada no válida. Por favor, introduce un número del 1 al 9. Presiona Enter para continuar...")


if __name__ == "__main__":
    jugar_gato()
