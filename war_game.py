import pygame
import random
import sys

pygame.init()

# 🖥️ الشاشة
screen = pygame.display.set_mode((800, 500))
clock = pygame.time.Clock()

# 🔤 الخطوط
font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 80)

# 🎨 الألوان
GREEN = (0,255,0)
BLUE = (0,0,255)
RED = (255,0,0)
WHITE = (255,255,255)
ORANGE = (255,165,0)
GRAY = (80,80,80)
BLACK = (0,0,0)

# 🎯 الأزرار
btn_up = pygame.Rect(700, 300, 70, 40)
btn_down = pygame.Rect(700, 350, 70, 40)
btn_left = pygame.Rect(100, 350, 70, 40)
btn_right = pygame.Rect(100, 300, 70, 40)
btn_shoot = pygame.Rect(400, 350, 70, 40)
btn_start = pygame.Rect(350, 300, 100, 40)
btn_restart = pygame.Rect(350, 300, 100, 40)
btn_exit = pygame.Rect(350, 400, 100, 40)

# 🎮 الحالات
MENU = "menu"
PLAYING = "playing"
GAME_OVER = "game_over"

state = MENU
winner = None

# 🔫 bullets
bullets = []
enemy_bullets = []
bullet_speed = 10

# ❤️ HP
player_hp = 6
enemy_hp = 6
damage = 1

# ⏱ hit effects
player_hit_time = 0
enemy_hit_time = 0

# 🎲 enemy movement
enemy_dx = random.choice([-3,3])
enemy_dy = random.choice([-3,3])

# 🧠 movement
move_up = move_down = move_left = move_right = False

# 🎮 entities
player = pygame.Rect(100, 200, 50, 50)
enemy = pygame.Rect(600, 200, 50, 50)

running = True

# 🔁 إعادة اللعبة
def reset_game():
    global player, enemy, bullets, enemy_bullets
    global player_hp, enemy_hp
    global enemy_dx, enemy_dy, winner
    global move_up, move_down, move_left, move_right

    player = pygame.Rect(100, 200, 50, 50)
    enemy = pygame.Rect(600, 200, 50, 50)

    bullets.clear()
    enemy_bullets.clear()

    player_hp = 6
    enemy_hp = 6

    enemy_dx = random.choice([-3,3])
    enemy_dy = random.choice([-3,3])

    move_up = move_down = move_left = move_right = False

    winner = None

# 🔁 اللعبة
while running:
    clock.tick(60)
    now = pygame.time.get_ticks()

    # 🎯 الأحداث
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = event.pos

            # 🟡 MENU
            if state == MENU:
                if btn_start.collidepoint(pos):
                    reset_game()
                    state = PLAYING
                elif btn_exit.collidepoint(pos):
                	running = False

            # 🟢 PLAYING
            elif state == PLAYING:
                if btn_up.collidepoint(pos): move_up = not move_up
                if btn_down.collidepoint(pos): move_down = not move_down
                if btn_left.collidepoint(pos): move_left = not move_left
                if btn_right.collidepoint(pos): move_right = not move_right

                if btn_shoot.collidepoint(pos):
                    bullets.append(pygame.Rect(player.x+50, player.y+20, 10,5))

            # 🔴 GAME OVER
            elif state == GAME_OVER:
                if btn_restart.collidepoint(pos):
                    reset_game()
                    state = PLAYING
                elif btn_exit.collidepoint(pos):
                	running = False

        if event.type == pygame.KEYDOWN and state == PLAYING:
            if event.key == pygame.K_SPACE:
                bullets.append(pygame.Rect(player.x+50, player.y+20, 10,5))

    # ⚙️ تحديث اللعب
    if state == PLAYING:

        if move_up: player.y -= 3
        if move_down: player.y += 3
        if move_left: player.x -= 3
        if move_right: player.x += 3

        # 🔫 player bullets
        for b in bullets[:]:
            b.x += bullet_speed
            if b.colliderect(enemy):
                enemy_hp -= damage
                enemy_hit_time = now
                bullets.remove(b)
            elif b.x > 800:
                bullets.remove(b)

        # 🔫 enemy shooting
        if random.randint(0,100) < 3:
            enemy_bullets.append(pygame.Rect(enemy.x, enemy.y+20, 10,5))

        for b in enemy_bullets[:]:
            b.x -= bullet_speed
            if b.colliderect(player):
                player_hp -= damage
                player_hit_time = now
                enemy_bullets.remove(b)
            elif b.x < 0:
                enemy_bullets.remove(b)

        # 🎲 enemy movement
        enemy.x += enemy_dx
        enemy.y += enemy_dy

        if random.randint(0,100) < 3:
            enemy_dx = random.choice([-3,3])
            enemy_dy = random.choice([-3,3])

        if enemy.x < 0 or enemy.x > 750:
            enemy_dx *= -1
        if enemy.y < 0 or enemy.y > 450:
            enemy_dy *= -1
        player.x = max(0, min(player.x, 750))
        player.y = max(0, min(player.y, 450)) 
           
        # 💀 الموت
        if player_hp <= 0:
            winner = "enemy"
            state = GAME_OVER

        if enemy_hp <= 0:
            winner = "player"
            state = GAME_OVER


    # 🟡 MENU
    if state == MENU:
        screen.fill(BLACK)
        screen.blit(big_font.render("WAR GAME", True, RED), (220,150))
        pygame.draw.rect(screen, (0,200,0), btn_start)
        screen.blit(font.render("START", True, ORANGE), (btn_start.x+20, btn_start.y+10))
        pygame.draw.rect(screen, RED, btn_exit)
        screen.blit(font.render("EXIT", True,WHITE), (btn_exit.x+25, btn_exit.y+10))

    # 🟢 PLAYING
    elif state == PLAYING:
        screen.fill(WHITE)
        pygame.draw.rect(screen, RED if now-player_hit_time<2000 else GREEN, player)
        pygame.draw.rect(screen, RED if now-enemy_hit_time<2000 else BLUE, enemy)

        for b in bullets:
            pygame.draw.rect(screen, RED, b)

        for b in enemy_bullets:
            pygame.draw.rect(screen, (255,255,0), b)

        screen.blit(font.render(f"HP: {player_hp}", True, BLACK), (10,10))
        screen.blit(font.render(f"Enemy: {enemy_hp}", True, BLACK), (620,10))

        # 🎯 الأزرار
        pygame.draw.rect(screen, BLACK, btn_up)
        pygame.draw.rect(screen, BLACK, btn_down)
        pygame.draw.rect(screen, GRAY, btn_left)
        pygame.draw.rect(screen, GRAY, btn_right)
        pygame.draw.rect(screen, (200,0,0), btn_shoot)

        screen.blit(font.render("UP", True, WHITE), (btn_up.x+15, btn_up.y+10))
        screen.blit(font.render("DOWN", True, WHITE), (btn_down.x+5, btn_down.y+10))
        screen.blit(font.render("LEFT", True, WHITE), (btn_left.x+5, btn_left.y+10))
        screen.blit(font.render("RIGHT", True, WHITE), (btn_right.x+5, btn_right.y+10))
        screen.blit(font.render("FIRE", True, WHITE), (btn_shoot.x+5, btn_shoot.y+10))

    # 🔴 GAME OVER
    elif state == GAME_OVER:
        screen.fill(BLACK)

        screen.blit(big_font.render("GAME OVER", True, RED), (240,150))

        if winner == "player":
            screen.blit(font.render("YOU WIN!", True, WHITE), (350,250))
        else:
            screen.blit(font.render("YOU LOSE!", True, ORANGE), (350,250))

        pygame.draw.rect(screen, (0,200,0), btn_restart)
        screen.blit(font.render("RESTART", True, WHITE), (btn_restart.x+5, btn_restart.y+10))
        pygame.draw.rect(screen, RED, btn_exit)
        screen.blit(font.render("EXIT", True,WHITE), (btn_exit.x+25, btn_exit.y+10))

    pygame.display.update()

pygame.quit()