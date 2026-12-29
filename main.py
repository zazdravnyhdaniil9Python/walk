import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((640, 480))
clock = pygame.time.Clock()

x, y, vy = 300, 100, 0
on_ground = True

#МЕНЯТЬ ТОЛЬКО ЭТИ ЧЕТЫРЕ ЧИСЛА
GRAVITY = 0.8    # вес: 0.3 — плавный прыжок, 1.5 — резкий
JUMP = -12       # высота прыжка (минус = вверх): -8 ниже, -16 выше. Плюс — нырок вниз
FLOOR = 440      # где пол: меняется и линия, и где персонаж встаёт (одно число на оба)
SPD = 5          # скорость ходьбы. С прыжком не связана вообще
#БОЛЬШЕ НИЧЕГО НЕ ТРОГАТЬ (только если надо)

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    x += (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * SPD
    x = max(0, min(x, 600))

    if keys[pygame.K_SPACE] and on_ground:
        vy, on_ground = JUMP, False

    vy += GRAVITY
    y += vy

    if y + 60 >= FLOOR:
        y, vy, on_ground = FLOOR - 60, 0, True

    screen.fill((30, 30, 40))
    pygame.draw.rect(screen, (255, 140, 0), (x, y, 40, 60))
    pygame.draw.line(screen, (200, 200, 200), (0, FLOOR), (640, FLOOR), 2)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()