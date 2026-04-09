import pygame
import random

# Inisialisasi pygame
pygame.init()

# Ukuran layar
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Dodger")

# Warna
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

clock = pygame.time.Clock()

# =========================
# CLASS INDUK (PARENT)
# =========================
class GameObject:
    def __init__(self, x, y, width, height, color):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)

    def update(self):
        pass


# =========================
# CLASS PLAYER
# =========================
class Player(GameObject):
    def __init__(self):
        super().__init__(WIDTH//2, HEIGHT-60, 40, 40, BLUE)
        self.speed = 5
        self.score = 0

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.x < WIDTH - self.rect.width:
            self.rect.x += self.speed


# =========================
# CLASS ENEMY (INHERITANCE)
# =========================
class Enemy(GameObject):
    def __init__(self):
        x = random.randint(0, WIDTH-30)
        super().__init__(x, 0, 30, 30, RED)
        self.speed = random.randint(3, 6)

    def update(self):
        self.rect.y += self.speed
        if self.rect.y > HEIGHT:
            self.rect.y = 0
            self.rect.x = random.randint(0, WIDTH-30)


# =========================
# CLASS ITEM (INHERITANCE)
# =========================
class Item(GameObject):
    def __init__(self):
        x = random.randint(0, WIDTH-20)
        super().__init__(x, 0, 20, 20, YELLOW)
        self.speed = 4

    def update(self):
        self.rect.y += self.speed
        if self.rect.y > HEIGHT:
            self.rect.y = 0
            self.rect.x = random.randint(0, WIDTH-20)


# =========================
# MAIN GAME
# =========================
def main():
    player = Player()
    enemies = [Enemy() for _ in range(3)]
    items = [Item() for _ in range(2)]

    font = pygame.font.SysFont(None, 30)
    running = True

    while running:
        screen.fill((0, 0, 0))

        # Event
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Input
        keys = pygame.key.get_pressed()
        player.move(keys)

        # Update musuh
        for enemy in enemies:
            enemy.update()
            if player.rect.colliderect(enemy.rect):
                print("GAME OVER")
                running = False

        # Update item
        for item in items:
            item.update()
            if player.rect.colliderect(item.rect):
                player.score += 1
                item.rect.y = 0
                item.rect.x = random.randint(0, WIDTH-20)

        # Draw semua objek
        player.draw()

        for enemy in enemies:
            enemy.draw()

        for item in items:
            item.draw()

        # Score
        score_text = font.render(f"Score: {player.score}", True, WHITE)
        screen.blit(score_text, (10, 10))

        pygame.display.update()
        clock.tick(60)

    pygame.quit()


# Jalankan game
if __name__ == "__main__":
    main()