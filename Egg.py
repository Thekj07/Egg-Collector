import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🥚 Egg Collector Deluxe")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_BLUE = (173, 216, 230)
RED = (255, 0, 0)
SCORE_BG = (255, 215, 0)
EGG_COLORS = [
    (255, 255, 255),  # White
    (255, 255, 0),    # Yellow
    (0, 255, 0),      # Green
    (0, 191, 255),    # Blue
    (255, 105, 180),  # Pink
    (255, 165, 0),    # Orange
]

# Clock and FPS
clock = pygame.time.Clock()
FPS = 60

# Fonts
score_font = pygame.font.SysFont("comicsansms", 32, bold=True)
big_font = pygame.font.SysFont("comicsansms", 48, bold=True)

# Basket (C-shaped bowl)
basket_width = 140
basket_height = 80
basket = pygame.Rect(WIDTH // 2 - basket_width // 2, HEIGHT - 90, basket_width, basket_height)
basket_speed = 7

# Eggs
egg_radius = 20
eggs = []
egg_fall_speed = 2.5
egg_spawn_delay = 60
frame_count = 0

# Game state
score = 0
missed = 0
max_misses = 4


def draw_c_bowl():
    """Draws a C-shaped bowl (opening facing up) using arcs"""
    thickness = 10
    outer = pygame.Rect(basket.x, basket.y, basket.width, basket.height)
    pygame.draw.arc(screen, (139, 69, 19), outer, 3.14, 0, thickness + 3)
    pygame.draw.arc(screen, (139, 69, 19), outer, 3.8, 5.6, thickness + 5)


def draw_egg(egg_rect, color):
    pygame.draw.ellipse(screen, color, egg_rect)


def draw_rounded_game_area():
    pygame.draw.ellipse(screen, (240, 240, 240), (30, 30, WIDTH - 60, HEIGHT - 60))


def draw_score():
    pygame.draw.rect(screen, SCORE_BG, (10, 10, 140, 40), border_radius=10)
    score_text = score_font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 15))


def draw_missed():
    missed_text = score_font.render(f"Missed: {missed}", True, RED)
    screen.blit(missed_text, (WIDTH - 170, 15))


def show_game_over():
    over = big_font.render("Game Over!", True, RED)
    screen.blit(over, (WIDTH // 2 - 130, HEIGHT // 2 - 40))
    pygame.display.flip()
    pygame.time.delay(2500)


# Game loop
running = True
while running:
    screen.fill(WHITE)
    draw_rounded_game_area()
    frame_count += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Basket movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket.left > 30:
        basket.x -= basket_speed
    if keys[pygame.K_RIGHT] and basket.right < WIDTH - 30:
        basket.x += basket_speed

    # Egg spawn
    if frame_count % egg_spawn_delay == 0:
        x = random.randint(60, WIDTH - 60)
        color = random.choice(EGG_COLORS)
        rect = pygame.Rect(x, 0, egg_radius * 2, egg_radius * 2 + 10)
        eggs.append({"rect": rect, "color": color})

    # Move & draw eggs
    for egg in eggs[:]:
        egg["rect"].y += egg_fall_speed
        draw_egg(egg["rect"], egg["color"])

        # ✅ Updated collision logic: egg is mostly inside collector (with side margin)
        margin = 10  # Allow small overflow on sides
        if (
            egg["rect"].top >= basket.top and
            egg["rect"].bottom <= basket.bottom and
            egg["rect"].left >= basket.left - margin and
            egg["rect"].right <= basket.right + margin
        ):
            eggs.remove(egg)
            score += 1

        elif egg["rect"].y > HEIGHT:
            eggs.remove(egg)
            missed += 1

    # Draw all UI elements
    draw_c_bowl()
    draw_score()
    draw_missed()

    pygame.display.flip()
    clock.tick(FPS)

    # Game over condition
    if missed >= max_misses:
        show_game_over()
        running = False
