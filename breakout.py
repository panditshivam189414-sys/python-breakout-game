import pygame
import sys

# 1. Initialize pygame-ce
pygame.init()

# 2. Constants (colors $ screen size)
WIDTH, HEIGHT = 800, 600
FPS = 60

BG_COLOR = (26, 26, 46)          # Deep navy-slate ("#1a1a2e")
PADDLE_COLOR = (0, 245, 212)     # Neon cyan ("#00f5d4")
BALL_COLOR = (255, 230, 109)     # Bright yellow ("#ffe66d")
BRICK_COLORS = [
    (255, 107, 107), # Coral red
    (255, 159, 67),  # Amber orange
    (254, 202,87),   # Gold yellow
    (72, 219, 251),  # Sky cyan
    (29, 209, 161),  # Mint green
]

# 3. Create window & clock
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Breakout - pygame-ce")
clock = pygame.time.Clock()

# 4. Create the paddle using pygame.Rect (x, y, width, height)
paddle = pygame.Rect(WIDTH // 2 - 55, HEIGHT - 40, 110, 15)
paddle_speed = 8

# Ball (using a Rect for clean collision math)
ball = pygame.Rect(WIDTH // 2 - 10, HEIGHT // 2, 20, 20)
ball_dx = 5
ball_dy = -5

# Destructible brick grid (5 rows x 10 columns)
ROWS, COLS = 5, 10
BRICK_W, BRICK_H = 70, 22
BRICK_GAP = 6
START_X = (WIDTH - (COLS * BRICK_W + (COLS - 1) * BRICK_GAP)) // 2
START_Y = 60

bricks = []
for row in range(ROWS):
    for col in range (COLS):
        x = START_X + col * (BRICK_W + BRICK_GAP)
        y = START_Y + row * (BRICK_H + BRICK_GAP)
        brick_rect = pygame.Rect(x, y, BRICK_W, BRICK_H)
        bricks.append((brick_rect, BRICK_COLORS[row]))        
# Ui & Game State
font = pygame.font.SysFont("arial", 22, bold=True)
big_font = pygame.font.SysFont("arial", 42, bold=True)
TEXT_COLOR = (248, 250, 252)  # Crisp off-white (#f8fafc)

score = 0
lives = 3
game_over = False
won = False

def reset_game():
    global score, lives, game_over, won, ball_dx, ball_dy, bricks
    score = 0
    lives = 3
    game_over = False
    won = False
    paddle.centerx = WIDTH // 2
    ball.center = (WIDTH  // 2, HEIGHT // 2)
    ball_dx, ball_dy = 5, -5
    bricks = []
    for row in range(ROWS):
        for col in range(COLS):
            x = START_X + col * (BRICK_W + BRICK_GAP)
            y = START_Y + row * (BRICK_H + BRICK_GAP)
            bricks.append((pygame.Rect(x, y, BRICK_W, BRICK_H), BRICK_COLORS[row]))

# 5. Main game loop
while True:
    # A. Handle events (like clicking the X button)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            if game_over or won:
                reset_game()

    # B. Read continuous keyboard input
    if not game_over and not won:
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and paddle.left > 0:
            paddle.x -= paddle_speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and paddle.right < WIDTH:
            paddle.x += paddle_speed

        # Move ball
        ball.x += ball_dx
        ball.y += ball_dy

        # Bounce off left, right, and top walls
        if ball.left <= 0 or ball.right >= WIDTH:
            ball_dx *= -1
        if ball.top <= 0:
            ball_dy *= -1

        # Bounce off paddle
        if ball.colliderect(paddle) and ball_dy > 0:
            ball_dy *= -1

        # Hit bricks (loop over a slice copy bricks[:] so we can safely remove while looping)
        for brick_rect, color in bricks[:]:
            if ball.colliderect(brick_rect):
                bricks.remove((brick_rect, color))
                score += 10
                ball_dy *= -1
                break
            
            if not bricks:
                won = True

        # Reset ball if it falls  below the screen
        if ball.top > HEIGHT:
            lives -= 1
            if lives <= 0:
                game_over = True
            else:
                ball.center = (WIDTH // 2, HEIGHT // 2)
                ball_dy = -5

    # C. Draw everything
    screen.fill(BG_COLOR)
    pygame.draw.rect(screen, PADDLE_COLOR, paddle, border_radius=6)
    pygame.draw.ellipse(screen, BALL_COLOR, ball)
    for brick_rect, color in bricks:
        pygame.draw.rect(screen, color, brick_rect, border_radius=4)

    # Score & Lives HUD
    score_text = font.render(f"Score: {score}", True, TEXT_COLOR)
    lives_text = font.render(f"Lives: {lives}", True, TEXT_COLOR)
    screen.blit(score_text, (20, 15))
    screen.blit(lives_text, (WIDTH - 110, 15))

    # Win / Game Over overplay
    if game_over or won:
        msg = "YOU WIN!" if won else "GAME OVER"
        color = (29, 209, 161) if won else (255, 107, 107)
        title = big_font.render(msg, True, color)
        sub = font.render("Press R to Play Again", True, TEXT_COLOR)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 -20)))
        screen.blit(sub, sub.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 25)))

    # D. Refresh screen & lock speed to 60 FPS
    pygame.display.flip()
    clock.tick(FPS)