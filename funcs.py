import pygame
import random
import string
import sys


class Button:
    def __init__(self, x, y, text, width=250, color=(0, 0, 255), hower_color=(100, 100, 255), is_howered=False):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.rect = pygame.Rect(x, y, width, 50)
        self.hower_color = hower_color
        self.is_howered = is_howered

    def draw(self, screen, font):
        color = self.hower_color if self.is_howered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, (0, 0, 0), self.rect, 2, border_radius=10)
        text_surface = font.render(self.text, True, (0, 0, 0))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

    def check_hover(self, pos):
        self.is_howered = self.rect.collidepoint(pos)
        return self.is_howered

    def is_clicked(self, pos, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self.rect.collidepoint(pos)
        return False


def new_scene(screen, text=''):

    fade_speed = 10
    pause_duration = 1000
    fade_color = (0, 0, 0)

    fade_surface = pygame.Surface((screen.get_width(), screen.get_height()))
    fade_surface.fill(fade_color)

    for alpha in range(0, 256, fade_speed):
        fade_surface.set_alpha(alpha)
        screen.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(15)

    if pause_duration > 0:
        font = pygame.font.Font(None, 50)
        text_surface = font.render(text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(
            center=(screen.get_width()//2, screen.get_height()//2))
        screen.blit(text_surface, text_rect)
        pygame.display.update()
        pygame.time.delay(pause_duration)

    for alpha in range(255, -1, -fade_speed):
        fade_surface.set_alpha(alpha)
        screen.blit(fade_surface, (0, 0))
        pygame.display.update()
        pygame.time.delay(15)


def enter_sign(screen, font, text, pos, color=(0, 0, 0)):
    screen.blit(font.render(text, True, color), pos)


def bus_minigame(screen, clock, fps):
    # Препятствия
    obstacles_per_second = 20
    obstacles_speed = 5
    obstacles_on_map = []
    obstacles = [
        pygame.image.load('images/bus_minigame/grandpa.png'),
        pygame.image.load('images/bus_minigame/grandma.png'),
        pygame.image.load('images/bus_minigame/women.png'),
        pygame.image.load('images/bus_minigame/man.png')
    ]

    bg = pygame.image.load('images/bus_minigame/background.png')
    font = pygame.font.Font('fonts\\EpilepsySans.ttf', 30)

    # Игрок
    player_x = 550
    player_moves = [
        pygame.image.load('images/bus_minigame/player_go1.png'),
        pygame.image.load('images/bus_minigame/player_stay.png'),
        pygame.image.load('images/bus_minigame/player_go2.png')
    ]
    player_anim_count = 0
    move_speed = 15

    play_time = 3
    start_ticks = pygame.time.get_ticks()
    paused = False
    pause_time = 0

    running = True
    while running:
        screen.blit(bg, (0, 0))
        screen.blit(player_moves[player_anim_count], (player_x, 500))

        keys = pygame.key.get_pressed()

        if not paused:
            if keys[pygame.K_LEFT] and player_x > 100:
                player_x -= move_speed
            if keys[pygame.K_RIGHT] and player_x < 1130:
                player_x += move_speed

            if random.randint(1, obstacles_per_second) == 1:
                obstacles_on_map.append([random.randrange(100, 1130),
                                        -100, 85, 100, random.randrange(4)])

            if player_anim_count >= 2:
                player_anim_count = 0
            else:
                player_anim_count += 1

            for enemy in obstacles_on_map:
                enemy[1] += obstacles_speed
                if enemy[1] > 720:
                    obstacles_on_map.remove(enemy)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if not paused:
                    pause_start = pygame.time.get_ticks()
                    paused = True
                main_menu(screen, 1280, 720, font, True)
                if paused:
                    pause_time += pygame.time.get_ticks() - pause_start
                    paused = False

        if not paused:
            player_rect = pygame.Rect(player_x, 500, 85, 100)
            for enemy in obstacles_on_map:
                enemy_rect = pygame.Rect(
                    enemy[0], enemy[1], enemy[2], enemy[3])
                if player_rect.colliderect(enemy_rect):
                    running = False

        for enemy in obstacles_on_map:
            screen.blit(obstacles[enemy[4]], (enemy[0], enemy[1]))

        seconds = (pygame.time.get_ticks() - start_ticks - pause_time) / 1000
        if seconds > play_time:
            running = False
            return True
        enter_sign(screen, font,
                   f'Осталось до остановки:{int(play_time - seconds)}', (0, 0))
        pygame.display.update()
        clock.tick(fps)


def main_menu(screen, WIDTH, HEIGHT, font, cont):

    menu_bg = pygame.image.load('images/menu_bg.png')

    start_game_button = Button(WIDTH//2 - 100, HEIGHT//2 - 80, 'Начать игру')
    continue_game_button = Button(
        WIDTH//2 - 100, HEIGHT//2 - 80, 'Продолжить игру')
    quit_button = Button(WIDTH//2 - 100, HEIGHT//2, 'Выйти из игры')
    if cont:
        buttons = [continue_game_button, quit_button]
    else:
        buttons = [start_game_button, quit_button]

    running = True
    while running:

        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if start_game_button.is_clicked(mouse_pos, event):
                running = False

            if quit_button.is_clicked(mouse_pos, event):
                pygame.quit()
                sys.exit()

        for button in buttons:
            button.check_hover(mouse_pos)
        screen.blit(menu_bg, (0, 0))

        for button in buttons:
            button.draw(screen, font)

        pygame.display.update()


def quiz_game(screen, WIDTH, HEIGHT):
    FONT_SIZE = 20
    font = pygame.font.SysFont('couriernew', FONT_SIZE, bold=True)
    small_font = pygame.font.SysFont('couriernew', 15, bold=True)
    COLUMNS = WIDTH // FONT_SIZE
    drops = [random.randint(-HEIGHT, 0) for _ in range(COLUMNS)]
    clock = pygame.time.Clock()
    right_sound = pygame.mixer.Sound('sounds/right.mp3')
    wrong_sound = pygame.mixer.Sound('sounds/wrong.mp3')
    test_sound = pygame.mixer.Sound('sounds/test_sound.mp3')
    sound_channel = pygame.mixer.Channel(1)
    sound_channel.play(test_sound)

    # Вопросы и ответы
    questions = [
        {
            "question": "1. Каково назначение конструкции 'if __name__ == '__main__':' в Python?",
            "answers": [
                "Чтобы проверить, выполняется ли программа напрямую",
                "Чтобы создать класс",
                "Чтобы импортировать модули"
            ],
            "correct": 0
        },
        {
            "question": "2. Что из перечисленного ниже НЕ является допустимым способом комментирования в Python?",
            "answers": [
                "// Однострочный комментарий",
                "# Однострочный комментарий",
                "''' Многострочный комментарий '''"
            ],
            "correct": 0
        },
        {
            "question": "3. Что выводит 'print(list(range(5)))'?",
            "answers": [
                "[1, 2, 3, 4, 5]",
                "[0, 1, 2, 3, 4]",
                "(0, 1, 2, 3, 4)"
            ],
            "correct": 1
        },
        {
            "question": "4. Что из перечисленного НЕ является правильным способом открытия файла в Python?",
            "answers": [
                "open('file.txt', 'r')",
                "open('file.txt', 'w')",
                "open('file.txt', 'x+')",
            ],
            "correct": 2
        },
        {
            "question": "5. Что делает функция 'enumerate()' в Python?",
            "answers": [
                "Возвращает итератор кортежей, содержащих подсчеты и значения",
                "Подсчитывает количество элементов в итерируемой таблице",
                "Сортирует элементы в итерируемой таблице"
            ],
            "correct": 0
        }
    ]

    current_question = 0
    score = 0
    buttons = []
    result_text = ""
    for i in range(3):
        buttons.append(Button(WIDTH//2 - 250, 200 + i*100,
                       "", 550, (50, 50, 150), (100, 100, 200)))

    running = True
    while running:
        mouse_pos = pygame.mouse.get_pos()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i, button in enumerate(buttons):
                    if button.rect.collidepoint(mouse_pos):
                        if i == questions[current_question]["correct"]:
                            score += 1
                            result_text = "Правильно!"
                            right_sound.play()
                        else:
                            result_text = "Неправильно! Правильный ответ: " + \
                                questions[current_question]["answers"][questions[current_question]["correct"]]
                            wrong_sound.play()
                        current_question += 1
                        if current_question >= len(questions):
                            running = False

        for i in range(len(drops)):
            if drops[i] * FONT_SIZE > HEIGHT and random.random() > 0.975:
                drops[i] = 0

            drops[i] += 1

        screen.fill((0, 0, 0))

        for i in range(len(drops)):
            for j in range(max(0, drops[i] - random.randint(5, 15)), drops[i]):
                char = random.choice(
                    string.ascii_letters + string.digits + string.punctuation)
                color = (0, 255, 0) if j == drops[i] - 1 else (0, 100, 0)
                text = font.render(char, True, color)
                screen.blit(text, (i * FONT_SIZE, j * FONT_SIZE))

        if current_question >= len(questions):
            sound_channel.stop()
            text = f"Тест завершен! Ваш результат: {score}/{len(questions)}"
            text_surface = font.render(text, True, (0, 255, 0))
            text_rect = text_surface.get_rect(center=(WIDTH//2, HEIGHT//2))
            screen.blit(text_surface, text_rect)
            exit_button = Button(WIDTH//2 - 100, HEIGHT//2 + 100, "Выход")
            exit_button.check_hover(mouse_pos)
            exit_button.draw(screen, font)
        else:
            question_text = questions[current_question]["question"]
            text_surface = font.render(question_text, True, (0, 0, 255))
            screen.blit(text_surface, (50, 50))
            for i, button in enumerate(buttons):
                button.text = questions[current_question]["answers"][i]
                button.check_hover(mouse_pos)
                button.draw(screen, small_font)
            if result_text:
                result_surface = small_font.render(
                    result_text, True, (255, 255, 0))
                screen.blit(result_surface, (50, HEIGHT - 100))
        if not sound_channel.get_busy() and current_question < len(questions):
            sound_channel.play(test_sound)
        pygame.display.update()
        clock.tick(20)
