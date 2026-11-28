import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 1000, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Doomsday Delivery - Survival Runner")

# Theme Colors
WASTELAND = (40, 35, 30)
ROAD_BORDER = (100, 80, 60)
TRUCK_GREEN = (60, 90, 50)
OBSTACLE_RED = (140, 40, 40)
FUEL_ORANGE = (255, 140, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 50, 50)

# Fonts
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 55)


def main():
    clock = pygame.time.Clock()

    # Truck variables
    truck_x = WIDTH // 2 - 25
    truck_y = HEIGHT - 110
    truck_w, truck_h = 50, 90
    truck_speed = 6

    # Obstacle variables
    obs_x = random.randint(110, WIDTH - 160)
    obs_y = -150
    obs_w, obs_h = 50, 80
    obs_speed = 3.5

    # Fuel variables
    fuel_x = random.randint(110, WIDTH - 150)
    fuel_y = -300
    fuel_r = 18
    fuel_speed = 3.5

    # Game stats
    fuel_level = 100.0
    score = 0
    running = True

    while running:
        screen.fill(WASTELAND)

        # Draw road borders
        pygame.draw.rect(screen, ROAD_BORDER, (0, 0, 100, HEIGHT))
        pygame.draw.rect(screen, ROAD_BORDER,
                         (WIDTH - 100, 0, 100, HEIGHT))

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Keyboard controls
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT] and truck_x > 105:
            truck_x -= truck_speed

        if keys[pygame.K_RIGHT] and truck_x < WIDTH - 105 - truck_w:
            truck_x += truck_speed

        # Move obstacle
        obs_y += obs_speed

        if obs_y > HEIGHT:
            obs_y = -150
            obs_x = random.randint(110, WIDTH - 160)
            obs_speed += 0.05
            score += 1

        # Move fuel
        fuel_y += fuel_speed

        if fuel_y > HEIGHT:
            fuel_y = -400
            fuel_x = random.randint(110, WIDTH - 150)

        # Fuel decreases
        fuel_level -= 0.04

        if fuel_level <= 0:
            fuel_level = 0
            running = False

        # Collision rectangles
        truck_rect = pygame.Rect(
            truck_x, truck_y, truck_w, truck_h
        )

        obs_rect = pygame.Rect(
            obs_x, obs_y, obs_w, obs_h
        )

        fuel_rect = pygame.Rect(
            fuel_x - fuel_r,
            fuel_y - fuel_r,
            fuel_r * 2,
            fuel_r * 2
        )

        # Obstacle collision
        if truck_rect.colliderect(obs_rect):
            running = False

        # Fuel collection
        if truck_rect.colliderect(fuel_rect):
            fuel_level = min(100.0, fuel_level + 35)
            fuel_y = -400
            fuel_x = random.randint(110, WIDTH - 150)
            score += 5

        # Draw truck
        pygame.draw.rect(
            screen, TRUCK_GREEN,
            (truck_x, truck_y, truck_w, truck_h),
            border_radius=8
        )

        pygame.draw.rect(
            screen, (40, 60, 30),
            (truck_x + 5, truck_y + 25, truck_w - 10, 25)
        )

        # Draw obstacle
        pygame.draw.rect(
            screen, OBSTACLE_RED,
            (obs_x, obs_y, obs_w, obs_h),
            border_radius=6
        )

        # Draw fuel canister
        pygame.draw.circle(
            screen, FUEL_ORANGE,
            (int(fuel_x), int(fuel_y)), fuel_r
        )

        pygame.draw.circle(
            screen, WHITE,
            (int(fuel_x), int(fuel_y)), fuel_r - 5, 2
        )

        # Fuel meter
        pygame.draw.rect(
            screen, WHITE, (20, 20, 180, 22), 2
        )

        fill_width = int(1.76 * fuel_level)

        pygame.draw.rect(
            screen, FUEL_ORANGE,
            (22, 22, fill_width, 18)
        )

        fuel_label = font.render("FUEL", True, WHITE)
        screen.blit(fuel_label, (210, 18))

        # Score
        score_text = font.render(
            f"Score: {score}", True, WHITE
        )
        screen.blit(score_text, (20, 55))

        pygame.display.flip()
        clock.tick(60)

    # Game Over screen
    game_over = True

    while game_over:
        screen.fill(BLACK)

        game_over_text = big_font.render(
            f"WASTELAND RUN OVER! Score: {score}",
            True, RED
        )

        restart_text = font.render(
            "Press R to Retry or ESC to Quit",
            True, WHITE
        )

        screen.blit(
            game_over_text,
            (WIDTH // 2 - game_over_text.get_width() // 2,
             HEIGHT // 2 - 30)
        )

        screen.blit(
            restart_text,
            (WIDTH // 2 - restart_text.get_width() // 2,
             HEIGHT // 2 + 30)
        )

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_over = False
                    main()

                elif event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        clock.tick(30)


if __name__ == "__main__":
    main()