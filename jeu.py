import pygame
import random
import sys

# Initialisation de Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 150, 255)
YELLOW = (255, 255, 0)
RED = (255, 50, 50)

# Création de la fenêtre
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Attrape les étoiles !")
clock = pygame.time.Clock()

# Classe pour le joueur
class Player:
    def __init__(self):
        self.size = 40
        self.x = WIDTH // 2
        self.y = HEIGHT - 80
        self.speed = 5
        self.score = 0
        
    def move(self, keys):
        if keys[pygame.K_LEFT] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_RIGHT] and self.x < WIDTH - self.size:
            self.x += self.speed
            
    def draw(self, surface):
        pygame.draw.rect(surface, BLUE, (self.x, self.y, self.size, self.size))
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)

# Classe pour les étoiles
class Star:
    def __init__(self):
        self.size = 20
        self.x = random.randint(0, WIDTH - self.size)
        self.y = -self.size
        self.speed = random.randint(2, 5)
        
    def move(self):
        self.y += self.speed
        
    def draw(self, surface):
        pygame.draw.circle(surface, YELLOW, (self.x + self.size // 2, self.y + self.size // 2), self.size // 2)
        
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def is_off_screen(self):
        return self.y > HEIGHT

# Initialisation du jeu
player = Player()
stars = []
spawn_timer = 0
game_over = False
font = pygame.font.Font(None, 36)
big_font = pygame.font.Font(None, 72)

# Boucle principale du jeu
running = True
while running:
    clock.tick(FPS)
    
    # Gestion des événements
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_SPACE:
                # Redémarrer le jeu
                player = Player()
                stars = []
                game_over = False
                spawn_timer = 0
    
    if not game_over:
        # Déplacement du joueur
        keys = pygame.key.get_pressed()
        player.move(keys)
        
        # Apparition des étoiles
        spawn_timer += 1
        if spawn_timer > 40:
            stars.append(Star())
            spawn_timer = 0
        
        # Déplacement et vérification des étoiles
        for star in stars[:]:
            star.move()
            
            # Collision avec le joueur
            if player.get_rect().colliderect(star.get_rect()):
                player.score += 10
                stars.remove(star)
            
            # Étoile hors écran = game over
            elif star.is_off_screen():
                game_over = True
    
    # Affichage
    screen.fill(BLACK)
    
    if not game_over:
        player.draw(screen)
        for star in stars:
            star.draw(screen)
        
        # Afficher le score
        score_text = font.render(f"Score: {player.score}", True, WHITE)
        screen.blit(score_text, (10, 10))
    else:
        # Écran de game over
        game_over_text = big_font.render("GAME OVER!", True, RED)
        score_text = font.render(f"Score final: {player.score}", True, WHITE)
        restart_text = font.render("Appuyez sur ESPACE pour rejouer", True, WHITE)
        
        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - 100))
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2))
        screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + 50))
    
    pygame.display.flip()

pygame.quit()
sys.exit()