import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 400
BLOCK = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
BLUE = (0, 100, 255)

clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 25)
game_over_font = pygame.font.SysFont("Arial", 40)


def draw_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))


def message(text, color, y):
    msg = game_over_font.render(text, True, color)
    rect = msg.get_rect(center=(WIDTH // 2, y))
    screen.blit(msg, rect)


def game():
    # Snake starts at center
    x = WIDTH // 2
    y = HEIGHT // 2

    x_change = BLOCK
    y_change = 0

    snake = []
    length = 1

    food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
    food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

    score = 0

    running = True
    game_over = False

    while running:

        while game_over:

            screen.fill(BLACK)

            message("GAME OVER", RED, HEIGHT // 2 - 40)
            message("Press R to Restart", WHITE, HEIGHT // 2 + 10)
            message("Press Q to Quit", WHITE, HEIGHT // 2 + 60)

            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_r:
                        game()

                    if event.key == pygame.K_q:
                        pygame.quit()
                        sys.exit()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -BLOCK
                    y_change = 0

                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = BLOCK
                    y_change = 0

                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -BLOCK
                    x_change = 0

                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = BLOCK
                    x_change = 0

        x += x_change
        y += y_change

        # Wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over = True

        screen.fill(BLACK)

        pygame.draw.rect(screen, RED, (food_x, food_y, BLOCK, BLOCK))

        snake_head = [x, y]
        snake.append(snake_head)

        if len(snake) > length:
            del snake[0]

        # Self collision
        for segment in snake[:-1]:
            if segment == snake_head:
                game_over = True

        for segment in snake:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], BLOCK, BLOCK))

        # Food collision
        if x == food_x and y == food_y:

            food_x = random.randrange(0, WIDTH - BLOCK, BLOCK)
            food_y = random.randrange(0, HEIGHT - BLOCK, BLOCK)

            length += 1
            score += 10

        draw_score(score)

        pygame.display.update()

        clock.tick(10)

    pygame.quit()


if __name__ == "__main__":
    game()