import pygame
import sys

# Initialize pygame
pygame.init()

# Window size
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bouncing Ball - No Kivy")

# Ball properties
ball_size = 50
ball_x = WIDTH // 2
ball_y = HEIGHT // 2
velocity_x = 5
velocity_y = 3

clock = pygame.time.Clock()

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Move ball
    ball_x += velocity_x
    ball_y += velocity_y

    # Bounce from walls
    if ball_x <= 0 or ball_x + ball_size >= WIDTH:
        velocity_x *= -1
    if ball_y <= 0 or ball_y + ball_size >= HEIGHT:
        velocity_y *= -1

    # Draw background
    screen.fill((0, 0, 0))  # black

    # Draw ball (red)
    pygame.draw.ellipse(screen, (255, 0, 0), (ball_x, ball_y, ball_size, ball_size))

    pygame.display.update()
    clock.tick(60)
