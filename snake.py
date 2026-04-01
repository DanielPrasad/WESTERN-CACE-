import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
WHITE = (255, 255, 255)

# Clock and font
CLOCK = pygame.time.Clock()
FONT = pygame.font.SysFont("arial", 24)

def draw_text(text, color, x, y):
    img = FONT.render(text, True, color)
    SCREEN.blit(img, (x, y))

def random_food():
    return (
        random.randrange(0, WIDTH, CELL_SIZE),
        random.randrange(0, HEIGHT, CELL_SIZE)
    )

def game_loop():
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = (CELL_SIZE, 0)
    food = random_food()
    score = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                    direction = (0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                    direction = (0, CELL_SIZE)
                elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                    direction = (-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                    direction = (CELL_SIZE, 0)

        # Move snake
        head_x, head_y = snake[0]
        dx, dy = direction
        new_head = (head_x + dx, head_y + dy)

        # Check collision with walls
        if (
            new_head[0] < 0 or new_head[0] >= WIDTH or
            new_head[1] < 0 or new_head[1] >= HEIGHT or
            new_head in snake
        ):
            return score

        snake.insert(0, new_head)

        # Check food collision
        if new_head == food:
            score += 1
            food = random_food()
            while food in snake:
                food = random_food()
        else:
            snake.pop()

        # Draw everything
        SCREEN.fill(BLACK)

        for segment in snake:
            pygame.draw.rect(SCREEN, GREEN, (segment[0], segment[1], CELL_SIZE, CELL_SIZE))

        pygame.draw.rect(SCREEN, RED, (food[0], food[1], CELL_SIZE, CELL_SIZE))
        draw_text(f"Score: {score}", WHITE, 10, 10)

        pygame.display.flip()
        CLOCK.tick(10)

def show_game_over(score):
    while True:
        SCREEN.fill(BLACK)
        draw_text("Game Over", WHITE, WIDTH // 2 - 70, HEIGHT // 2 - 40)
        draw_text(f"Final Score: {score}", WHITE, WIDTH // 2 - 80, HEIGHT // 2)
        draw_text("Press R to Restart or Q to Quit", WHITE, WIDTH // 2 - 170, HEIGHT // 2 + 40)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

while True:
    final_score = game_loop()
    show_game_over(final_score)
