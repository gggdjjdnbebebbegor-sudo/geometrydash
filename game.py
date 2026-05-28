import pygame
import random
import math

pygame.init()

# Окно
WIDTH = 1200
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Geometry Dash")

clock = pygame.time.Clock()

# Цвета
BG = (15, 15, 25)
GROUND = (40, 40, 40)
CYAN = (0, 255, 255)
RED = (255, 60, 60)
WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)

# Шрифт
font = pygame.font.SysFont("Arial", 40)

# Игрок
player_size = 50

player_x = 150
player_y = 300

player_vel_y = 0

gravity = 0.9
jump_power = -17

ground_y = 400

grounded = False

# Вращение
angle = 0

# Скорость игры
game_speed = 7

# Очки
score = 0

# Шипы
spikes = []

for i in range(5):

    spikes.append({
        "x": WIDTH + i * 350,
        "y": ground_y - 40,
        "size": 40
    })

# Частицы
particles = []

# Игра
running = True
dead = False

while running:

    clock.tick(60)

    # События
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and grounded and not dead:

                player_vel_y = jump_power
                grounded = False

    if not dead:

        # Физика
        player_vel_y += gravity
        player_y += player_vel_y

        # Пол
        if player_y >= ground_y - player_size:

            player_y = ground_y - player_size
            player_vel_y = 0
            grounded = True

        # Вращение
        if not grounded:
            angle += 8
        else:
            angle = 0

        # Шипы
        for spike in spikes:

            spike["x"] -= game_speed

            # Возврат шипа
            if spike["x"] < -100:

                spike["x"] = WIDTH + random.randint(300, 600)

                score += 1

            # Хитбокс
            player_rect = pygame.Rect(
                player_x,
                player_y,
                player_size,
                player_size
            )

            spike_rect = pygame.Rect(
                spike["x"],
                spike["y"],
                spike["size"],
                spike["size"]
            )

            # Смерть
            if player_rect.colliderect(spike_rect):

                dead = True

                # Частицы
                for i in range(40):

                    particles.append({

                        "x": player_x + 25,
                        "y": player_y + 25,

                        "velx": random.randint(-10, 10),
                        "vely": random.randint(-10, 10),

                        "size": random.randint(4, 8)
                    })

    # Частицы
    for p in particles:

        p["x"] += p["velx"]
        p["y"] += p["vely"]

        p["vely"] += 0.4

    # Рисование
    screen.fill(BG)

    # Линии фона
    for i in range(0, WIDTH, 60):

        pygame.draw.line(
            screen,
            (25, 25, 35),
            (i, 0),
            (i, HEIGHT),
            1
        )

    # Пол
    pygame.draw.rect(
        screen,
        GROUND,
        (0, ground_y, WIDTH, HEIGHT - ground_y)
    )

    # Игрок
    player_surface = pygame.Surface(
        (player_size, player_size),
        pygame.SRCALPHA
    )

    pygame.draw.rect(
        player_surface,
        CYAN,
        (0, 0, player_size, player_size),
        border_radius=5
    )

    rotated = pygame.transform.rotate(
        player_surface,
        angle
    )

    rect = rotated.get_rect(
        center=(player_x + 25, player_y + 25)
    )

    screen.blit(rotated, rect)

    # Шипы
    for spike in spikes:

        pygame.draw.polygon(
            screen,
            RED,
            [

                (spike["x"], spike["y"] + spike["size"]),

                (spike["x"] + spike["size"] / 2, spike["y"]),

                (spike["x"] + spike["size"], spike["y"] + spike["size"])

            ]
        )

    # Частицы
    for p in particles:

        pygame.draw.rect(
            screen,
            YELLOW,
            (p["x"], p["y"], p["size"], p["size"])
        )

    # Очки
    score_text = font.render(
        f"Score: {score}",
        True,
        WHITE
    )

    screen.blit(score_text, (20, 20))

    # Game Over
    if dead:

        game_over = font.render(
            "GAME OVER",
            True,
            RED
        )

        restart = pygame.font.SysFont(
            "Arial",
            25
        ).render(
            "Закрой окно чтобы выйти",
            True,
            WHITE
        )

        screen.blit(
            game_over,
            (WIDTH // 2 - 140, 200)
        )

        screen.blit(
            restart,
            (WIDTH // 2 - 150, 260)
        )

    pygame.display.update()

pygame.quit()