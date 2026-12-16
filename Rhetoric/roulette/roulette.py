import pygame
import math
import random
import sys

# Initialize Pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Roulette Game")

# Colors
GREEN = (0, 128, 0)
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)

# Fonts
font = pygame.font.SysFont("arial", 24, bold=True)
small_font = pygame.font.SysFont("arial", 18)

# Game variables
wheel_center = (WIDTH // 2, HEIGHT // 2 - 50)
wheel_radius = 200
ball_radius = 10
angle = 0
spin_speed = 0
ball_angle = random.uniform(0, 2 * math.pi)
spinning = False
result = None
bet_color = None
balance = 100

# Roulette wheel numbers and colors (simplified)
numbers = [
    (0, GREEN)
] + [(i, RED if i % 2 == 0 else BLACK) for i in range(1, 37)]

def draw_wheel():
    """Draw the roulette wheel segments."""
    segments = len(numbers)
    arc_angle = 2 * math.pi / segments

    for i, (num, color) in enumerate(numbers):
        start_angle = i * arc_angle
        end_angle = start_angle + arc_angle
        pygame.draw.arc(screen, color, 
                        (wheel_center[0]-wheel_radius, wheel_center[1]-wheel_radius, wheel_radius*2, wheel_radius*2),
                        start_angle, end_angle, wheel_radius)
    # Draw center
    pygame.draw.circle(screen, BLACK, wheel_center, 20)

def draw_ball():
    """Draw the ball on the spinning wheel."""
    x = wheel_center[0] + math.cos(ball_angle) * (wheel_radius - 20)
    y = wheel_center[1] + math.sin(ball_angle) * (wheel_radius - 20)
    pygame.draw.circle(screen, WHITE, (int(x), int(y)), ball_radius)

def get_number_from_angle(angle):
    """Determine which number the ball landed on."""
    angle = angle % (2 * math.pi)
    segment_angle = 2 * math.pi / len(numbers)
    index = int(angle // segment_angle)
    return numbers[index]

def draw_text():
    """Draw balance, bet, and result info."""
    balance_text = font.render(f"Balance: ${balance}", True, WHITE)
    screen.blit(balance_text, (20, 20))

    bet_text = font.render(f"Bet: {bet_color if bet_color else 'None'}", True, WHITE)
    screen.blit(bet_text, (20, 60))

    if result:
        res_text = font.render(f"Result: {result[0]} ({'Red' if result[1]==RED else 'Black' if result[1]==BLACK else 'Green'})", True, YELLOW)
        screen.blit(res_text, (20, 100))

def spin_wheel():
    global spin_speed, spinning, result, balance
    if not spinning and bet_color:
        spin_speed = random.uniform(0.3, 0.5)
        spinning = True
        result = None

def handle_result():
    global balance, result, spinning
    result = get_number_from_angle(ball_angle)
    winning_color = result[1]

    if bet_color == winning_color:
        balance += 10
    else:
        balance -= 10
    spinning = False

def main():
    global ball_angle, spin_speed, spinning, bet_color
    clock = pygame.time.Clock()
    running = True

    while running:
        screen.fill(GREEN)
        draw_wheel()
        draw_ball()
        draw_text()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    bet_color = RED
                elif event.key == pygame.K_b:
                    bet_color = BLACK
                elif event.key == pygame.K_SPACE:
                    spin_wheel()

        # Spin logic
        if spinning:
            ball_angle += spin_speed
            spin_speed *= 0.99  # slow down
            if spin_speed < 0.005:
                handle_result()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()