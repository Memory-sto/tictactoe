import pygame

pygame.init()
window = pygame.display.set_mode((450,450))
pygame.display.set_caption("TRES EN RAYA")

fondo = pygame.image.load('img/tictactoe_background.png')
circulo = pygame.image.load('img/circle.png')
equis = pygame.image.load('img/x.png')

fondo = pygame.transform.scale(fondo, (450,450))
circulo = pygame.transform.scale(circulo, (125,125))
equis = pygame.transform.scale(equis, (125,125))

coor = [[(40,50),(165,50),(290,50)],
        [(40,175),(165,175),(290,175)],
        [(40,300),(165,300),(290,300)]]

tablero = [['','',''],
           ['','',''],
           ['','','']]

turno = 'X'
game_over = False
clock = pygame.time.Clock()

def graficarfig():
    window.blit(fondo, (0,0))
    for fila in range (3):
        for col in range (3):
            if tablero [fila][col] == 'X':
                dibujar_x(fila,col)
            elif tablero [fila][col] == 'O':
                dibujar_o(fila,col)

def dibujar_x(fila,col):
    window.blit(equis, coor[fila][col])

def dibujar_o(fila,col):
    window.blit(circulo, coor[fila][col])
    
def verifganador():
    for i in range (3):
        if tablero[i][0] == tablero[i][1] == tablero[i][2] != '':
            return True
        if tablero[0][i] == tablero[1][i] == tablero[2][i] != '':
            return True
    if tablero[0][0] == tablero[1][1] == tablero[2][2] != '':
        return True
    if tablero[0][2] == tablero[1][1] == tablero[2][0] != '':
        return True
    return False
    
while not game_over:
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game_over == True
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mouseX, mouseY = event.pos
            if (mouseX >= 40 and mouseX < 415) and (mouseY >= 50 and mouseY < 425):
                fila = (mouseY - 50) // 125
                col = (mouseX -40) // 125
                if tablero[fila][col] == '':
                    tablero[fila][col] = turno
                    finthegame = verifganador()
                    if finthegame:
                        print(f"el jugador {turno} ha ganado")
                        game_over = True
                    turno = 'O' if turno == 'X' else 'X'       
    graficarfig()
    pygame.display.update()
    
pygame.quit()


