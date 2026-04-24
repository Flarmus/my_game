import pygame
import random
import string
import sys

# Инициализация pygame
pygame.init()

# Настройки окна
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Matrix Rain with Buttons")

# Цвета
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 100, 0)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)
BUTTON_COLOR = (50, 50, 50)
BUTTON_HOVER_COLOR = (70, 70, 70)

# Настройки матричного дождя
FONT_SIZE = 15
font = pygame.font.SysFont('couriernew', FONT_SIZE, bold=True)
COLUMNS = WIDTH // FONT_SIZE
drops = [random.randint(-HEIGHT, 0) for _ in range(COLUMNS)]
SPEED = 5

# Кнопки
class Button:
    def __init__(self, x, y, width, height, text, action=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.is_hovered = False
    
    def draw(self, surface):
        color = BUTTON_HOVER_COLOR if self.is_hovered else BUTTON_COLOR
        pygame.draw.rect(surface, color, self.rect, border_radius=5)
        pygame.draw.rect(surface, WHITE, self.rect, 2, border_radius=5)
        
        text_surf = font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
    
    def check_hover(self, pos):
        self.is_hovered = self.rect.collidepoint(pos)
        return self.is_hovered
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and self.is_hovered:
            if self.action:
                self.action()

# Действия для кнопок
def button1_action():
    print("Кнопка 1 нажата")

def button2_action():
    print("Кнопка 2 нажата")

def button3_action():
    print("Кнопка 3 нажата")
    pygame.quit()
    sys.exit()

# Создание кнопок
buttons = [
    Button(WIDTH//2 - 100, 150, 200, 50, "Кнопка 1", button1_action),
    Button(WIDTH//2 - 100, 250, 200, 50, "Кнопка 2", button2_action),
    Button(WIDTH//2 - 100, 350, 200, 50, "Выход", button3_action)
]

# Главный цикл
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        for button in buttons:
            button.handle_event(event)
    
    # Обновление позиции капель матрицы
    for i in range(len(drops)):
        if drops[i] * FONT_SIZE > HEIGHT and random.random() > 0.975:
            drops[i] = 0
        
        drops[i] += 1
    
    # Отрисовка матричного дождя
    screen.fill(BLACK)
    
    for i in range(len(drops)):
        for j in range(max(0, drops[i] - random.randint(5, 15)), drops[i]):
            char = random.choice(string.ascii_letters + string.digits + string.punctuation)
            color = GREEN if j == drops[i] - 1 else DARK_GREEN
            text = font.render(char, True, color)
            screen.blit(text, (i * FONT_SIZE, j * FONT_SIZE))
    
    # Отрисовка кнопок
    mouse_pos = pygame.mouse.get_pos()
    for button in buttons:
        button.check_hover(mouse_pos)
        button.draw(screen)
    
    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()