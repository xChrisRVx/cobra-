import pygame
import random

pygame.init()

LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()
FPS = 10

snake = [(100, 100)]
direcao = (20,0)

food_pos = (
    random.randint(0, LARGURA//20)*20,
    random.randint(0,ALTURA//20)*20
)



rodando = True
while rodando:
    clock.tick(FPS)
    for evento in pygame.event.get():
        if evento.type == pygame.quit:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_UP:
                direcao = (0, -20)
            if evento.key == pygame.K_DOWN:
                direcao = (0, 20)
            if evento.key == pygame.K_LEFT:
                direcao = (-20, 0)
            if evento.key == pygame.K_RIGHT:
                direcao = (20, 0)
head_x = snake[0][0] + direcao[0]
head_y = snake[0][1] + direcao[1]
nova_head = (head_x, head_y)

if(
    head_x < 0 or head_x >= LARGURA or head_y < 0 or head_y >= ALTURA
):
    rodando = False

if nova_head in snake:
    rodando = False

snake.insert(0, nova_head)
if nova_head == food_pos:
    food_pos = (random.randint(0, LARGURA // 20)* 20,
                random.randint(0, ALTURA // 20)* 20)
else:
    snake.pop()

tela.fill((30, 30, 30))

for segmento in snake:
    pygame.draw.rect(
        tela,
        (0,255,0)
        (segmento[0], segmento[1], 20, 20)
    )
    pygame.draw.rect(
        tela,
        (255,0,0)
        (food_pos[0], food_pos[1], 20, 20)
    )

pygame.display.flip()
pygame.quit()