import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Simple Shooting Game")

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

FPS = 60
clock = pygame.time.Clock()

font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 60)

player_width, player_height = 50, 40
player = pygame.Rect(WIDTH//2 - player_width//2, HEIGHT - player_height - 10, player_width, player_height)
player_speed = 5

bullets = []
bullet_speed = 7
max_bullets = 5

enemies = []
enemy_speed = 3
spawn_delay = 30
spawn_counter = 0

score = 0

def draw_game():
    WIN.fill(BLACK)

    pygame.draw.rect(WIN, BLUE, player)

    for bullet in bullets:
        pygame.draw.rect(WIN, WHITE, bullet)

    for enemy in enemies:
        pygame.draw.rect(WIN, RED, enemy)

    score_text = font.render(f"Score: {score}", True, WHITE)
    WIN.blit(score_text, (10, 10))

    pygame.display.update()

def game_over_screen():
    WIN.fill(BLACK)
    game_over_text = big_font.render("GAME OVER", True, RED)
    score_text = font.render(f"Your Score: {score}", True, WHITE)
    restart_text = font.render("Press R to Restart or Q to Quit", True, WHITE)

    WIN.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, HEIGHT//3))
    WIN.blit(score_text, (WIDTH//2 - score_text.get_width()//2, HEIGHT//2))
    WIN.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, HEIGHT//2 + 50))
    pygame.display.update()

def reset_game():
    global bullets, enemies, score, spawn_counter, player
    bullets = []
    enemies = []
    score = 0
    spawn_counter = 0
    player.x = WIDTH//2 - player_width//2

def main():
    global spawn_counter, score

    run = True
    game_over = False

    while run:
        clock.tick(FPS)

        if not game_over:
            spawn_counter += 1

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT] and player.left > 0:
                player.x -= player_speed
            if keys[pygame.K_RIGHT] and player.right < WIDTH:
                player.x += player_speed
            if keys[pygame.K_SPACE]:
                if len(bullets) < max_bullets:
                    bullet = pygame.Rect(player.centerx - 2, player.y, 5, 10)
                    bullets.append(bullet)

            for bullet in bullets[:]:
                bullet.y -= bullet_speed
                if bullet.bottom < 0:
                    bullets.remove(bullet)

            if spawn_counter >= spawn_delay:
                enemy = pygame.Rect(random.randint(0, WIDTH - 40), -40, 40, 40)
                enemies.append(enemy)
                spawn_counter = 0

            for enemy in enemies[:]:
                enemy.y += enemy_speed
                if enemy.top > HEIGHT:
                    enemies.remove(enemy)
                if enemy.colliderect(player):
                    game_over = True

            for bullet in bullets[:]:
                for enemy in enemies[:]:
                    if bullet.colliderect(enemy):
                        try:
                            bullets.remove(bullet)
                        except:
                            pass
                        try:
                            enemies.remove(enemy)
                        except:
                            pass
                        score += 1
                        break

            draw_game()

        else:
            game_over_screen()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r:
                        reset_game()
                        game_over = False
                    elif event.key == pygame.K_q:
                        run = False

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()