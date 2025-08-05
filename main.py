import pygame

pygame.init()

# --- Classes ---
class GameSprite(pygame.sprite.Sprite):
    def __init__(self, image, x_size, y_size, xcor, ycor, x_speed, y_speed):
        super().__init__()
        self.image = pygame.transform.scale(pygame.image.load(image), (x_size, y_size))
        self.x_speed = x_speed
        self.y_speed = y_speed
        self.rect = self.image.get_rect(topleft=(xcor, ycor))

    def draw(self):
        scr.blit(self.image, self.rect.topleft)

class Ball(GameSprite):
    def update(self):
        global bounce_count, PADDLE_SPEED

        self.rect.x += self.x_speed
        self.rect.y += self.y_speed

        if self.rect.bottom >= height + 2:
            self.y_speed *= -1
        elif self.rect.top <= -2:
            self.y_speed *= -1

        if self.rect.colliderect(left_paddle.rect):
            self.rect.left = left_paddle.rect.right
            self.x_speed = abs(self.x_speed)
            bounce.play()
            bounce_count += 1

        elif self.rect.colliderect(right_paddle.rect):
            self.rect.right = right_paddle.rect.left
            self.x_speed = -abs(self.x_speed)
            bounce.play()
            bounce_count += 1

            if abs(self.x_speed) < MAX_BALL_SPEED:
                self.x_speed += 1 if self.x_speed > 0 else -1

            if abs(self.y_speed) < MAX_BALL_SPEED:
                self.y_speed += 1 if self.y_speed > 0 else -1

            # Every 2 bounces, increase paddle speed
            if bounce_count % 2 == 0:
                PADDLE_SPEED += 1
                left_paddle.y_speed = PADDLE_SPEED
                right_paddle.y_speed = PADDLE_SPEED

class Paddle(GameSprite):
    def update(self):
        keys = pygame.key.get_pressed()

        if self == left_paddle:
            up, down = pygame.K_w, pygame.K_s
        else:
            up, down = pygame.K_UP, pygame.K_DOWN

        if keys[up] and self.rect.top > 0:
            self.rect.y -= self.y_speed
        if keys[down] and self.rect.bottom < height:
            self.rect.y += self.y_speed

# --- Main window ---
width, height = 1280, 720
scr = pygame.display.set_mode((width, height))
pygame.display.set_caption("Neon Pong")

# --- Game values ---
PADDLE_WIDTH, PADDLE_HEIGHT = 35, 160
BALL_SIZE = 45
PADDLE_MARGIN = 32
BALL_SPEED = 6
PADDLE_SPEED = 7
score_left = 0
score_right = 0
MAX_BALL_SPEED = 15
bounce_count = 0

# --- Sprites ---
ball = Ball("assets/sprites/ball.png", BALL_SIZE, BALL_SIZE,
            width // 2 - BALL_SIZE // 2, height // 2 - BALL_SIZE // 2,
            BALL_SPEED, BALL_SPEED)

left_paddle = Paddle("assets/sprites/paddle2.png", PADDLE_WIDTH, PADDLE_HEIGHT,
                     PADDLE_MARGIN, height // 2 - PADDLE_HEIGHT // 2,
                     0, PADDLE_SPEED)

right_paddle = Paddle("assets/sprites/paddle1.png", PADDLE_WIDTH, PADDLE_HEIGHT,
                      width - PADDLE_MARGIN - PADDLE_WIDTH, height // 2 - PADDLE_HEIGHT // 2,
                      0, PADDLE_SPEED)

line = GameSprite("assets/sprites/line.png", 25, height + 30, width // 2 - 25, -15, 0, 0)

# --- Font ---
font = pygame.font.Font("assets/font/NeonSans.ttf", 80)

# --- Function ---
def draw_glow_text(text, font, x, y, color, glow_color):
    glow_offsets = [(-1, -1), (1, -1), (-1, 1), (1, 1), (0, 0)]
    for dx, dy in glow_offsets:
        glow_text = font.render(text, True, glow_color)
        scr.blit(glow_text, (x + dx, y + dy))
    scr.blit(font.render(text, True, color), (x, y))

# --- Sounds ---
bounce = pygame.mixer.Sound("assets/sounds/bounce.wav")
score_sound = pygame.mixer.Sound("assets/sounds/score.wav")
bounce.set_volume(0.3)

# --- Main loop ---
running = True
clock = pygame.time.Clock()
FPS = 60

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    scr.fill((0, 0, 0))

    ball.update()
    left_paddle.update()
    right_paddle.update()

    if ball.rect.right <= -10:
        score_sound.play()
        pygame.time.delay(200)
        ball.rect.center = width // 2, height // 2
        ball.x_speed = BALL_SPEED
        ball.y_speed = BALL_SPEED
        bounce_count = 0
        PADDLE_SPEED = 7
        left_paddle.y_speed = PADDLE_SPEED
        right_paddle.y_speed = PADDLE_SPEED
        score_right += 1
        pygame.time.delay(1100)

    if ball.rect.left >= width + 10:
        score_sound.play()
        pygame.time.delay(200)
        ball.rect.center = width // 2, height // 2
        ball.x_speed = BALL_SPEED
        ball.y_speed = BALL_SPEED
        bounce_count = 0
        PADDLE_SPEED = 7
        left_paddle.y_speed = PADDLE_SPEED
        right_paddle.y_speed = PADDLE_SPEED
        score_left += 1
        pygame.time.delay(1100)

    draw_glow_text(f"{score_left}", font, 50, 50, (147, 204, 245), (83, 178, 245))
    draw_glow_text(f"{score_right}", font, 1180, 50, (247, 161, 211), (247, 67, 171))

    line.draw()
    ball.draw()
    left_paddle.draw()
    right_paddle.draw()

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
