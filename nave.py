import pygame
import random

pygame.init()

# Tela
largura = 800
altura = 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Space Shooter")

# Cores
preto = (0, 0, 0)
branco = (255, 255, 255)

# Jogador
player_x = 370
player_y = 500
player_vel = 5
player_dx = 0

# Inimigo
inimigo_x = random.randint(0, 760)
inimigo_y = 50
inimigo_vel_x = 4
inimigo_vel_y = 40

# Tiro
tiro_x = 0
tiro_y = player_y
tiro_vel = 10
tiro_ativo = False

# Pontuação
pontos = 0
fonte = pygame.font.Font(None, 36)

# Funções
def jogador(x, y):
    pygame.draw.rect(tela, branco, (x, y, 60, 20))

def inimigo(x, y):
    pygame.draw.rect(tela, branco, (x, y, 40, 20))

def disparar_tiro(x, y):
    pygame.draw.rect(tela, branco, (x + 28, y, 5, 10))

def mostrar_pontos():
    texto = fonte.render(f"Pontos: {pontos}", True, branco)
    tela.blit(texto, (10, 10))

def colisao(ix, iy, tx, ty):
    return abs(ix - tx) < 30 and abs(iy - ty) < 30

# Loop principal
rodando = True
clock = pygame.time.Clock()

while rodando:
    clock.tick(60)
    tela.fill(preto)

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                player_dx = -player_vel
            if evento.key == pygame.K_RIGHT:
                player_dx = player_vel
            if evento.key == pygame.K_SPACE:
                if not tiro_ativo:
                    tiro_x = player_x
                    tiro_y = player_y
                    tiro_ativo = True

        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                player_dx = 0

    # Movimento jogador
    player_x += player_dx

    if player_x < 0:
        player_x = 0
    if player_x > 740:
        player_x = 740

    # Movimento inimigo (clássico)
    inimigo_x += inimigo_vel_x

    if inimigo_x <= 0 or inimigo_x >= 760:
        inimigo_vel_x *= -1
        inimigo_y += inimigo_vel_y

    # Movimento tiro
    if tiro_ativo:
        disparar_tiro(tiro_x, tiro_y)
        tiro_y -= tiro_vel

        if tiro_y < 0:
            tiro_ativo = False

    # Colisão
    if tiro_ativo and colisao(inimigo_x, inimigo_y, tiro_x, tiro_y):
        tiro_ativo = False
        tiro_y = player_y
        pontos += 1

        inimigo_x = random.randint(0, 760)
        inimigo_y = 50

    # Game Over
    if inimigo_y > 460:
        rodando = False

    # Desenhar
    jogador(player_x, player_y)
    inimigo(inimigo_x, inimigo_y)
    mostrar_pontos()

    pygame.display.update()

pygame.quit()



