import funcs
import pygame

pygame.init()
pygame.display.set_caption('NVK')

FPS = 8
WIDTH = 1280
HEIGHT = 720
PLAYER_SPEED = 50
WALL = WIDTH - 150

player_x = 0
player_anim_count = 0
count_of_wait = 0

logo = pygame.image.load('images/logo.jpg')
rtf = pygame.image.load('images/RTF.webp')
room = pygame.image.load('images/room.png')
street = pygame.image.load('images/street.webp')
bus_stop = pygame.image.load('images/bus_stop.png')
room_with_pass = pygame.image.load('images/room_with_pass.png')
bus_stop_with_bus = pygame.image.load('images/bus_stop_with_bus.png')
now_location = room_with_pass
now_location = rtf

pygame.display.set_icon(logo)
screen = pygame.display.set_mode((WIDTH, HEIGHT))

bg_sound = pygame.mixer.Sound('sounds/background.mp3')
step_sound = pygame.mixer.Sound('sounds/step.mp3')
wooden_door_sound = pygame.mixer.Sound('sounds/wooden_door.mp3')
bus_stop_sound = pygame.mixer.Sound('sounds/bus_stop.mp3')
bus_sound = pygame.mixer.Sound('sounds/bus.mp3')
alarm_clock_sound = pygame.mixer.Sound('sounds/clock.mp3')
alarm_clock_channel = pygame.mixer.Channel(1)
walk_channel = pygame.mixer.Channel(2)
bg_channel = pygame.mixer.Channel(3)

walk_right = [
    pygame.image.load('images/player_right/right1.png'),
    pygame.image.load('images/player_right/right2.png'),
    pygame.image.load('images/player_right/right3.png'),
    pygame.image.load('images/player_right/right4.png'),
    pygame.image.load('images/player_right/right5.png'),
    pygame.image.load('images/player_right/right6.png'),
    pygame.image.load('images/player_right/right7.png'),
    pygame.image.load('images/player_right/right8.png')
]

walk_left = [
    pygame.image.load('images/player_left/left1.png'),
    pygame.image.load('images/player_left/left2.png'),
    pygame.image.load('images/player_left/left3.png'),
    pygame.image.load('images/player_left/left4.png'),
    pygame.image.load('images/player_left/left5.png'),
    pygame.image.load('images/player_left/left6.png'),
    pygame.image.load('images/player_left/left7.png'),
    pygame.image.load('images/player_left/left8.png'),
]

sleep_count = 0
sleep = [
    pygame.image.load('images/sleep_1.png'),
    pygame.image.load('images/sleep_2.png'),
    pygame.image.load('images/sleep_3.png'),
    pygame.image.load('images/sleep_4.png')
]

player_walk = {'left': walk_left, 'right': walk_right}
direction = 'right'
is_moving = False
is_sleeping = True

font = pygame.font.Font('fonts\\EpilepsySans.ttf', 30)

clock = pygame.time.Clock()
funcs.main_menu(screen, WIDTH, HEIGHT, font, False)
pygame.mixer.pause()

bg_channel.play(bg_sound)
pass_flag = True
running = True
while running:

    while is_sleeping:
        screen.blit(sleep[sleep_count], (0, 0))
        funcs.enter_sign(screen, font, 'Нажми пробел чтобы проснуться',
                         (450, 100), color=(255, 255, 255))
        pygame.display.update()
        if sleep_count == 3:
            sleep_count = 0
        else:
            sleep_count += 1
        if not alarm_clock_channel.get_busy():
            alarm_clock_channel.play(alarm_clock_sound)
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    is_sleeping = False
        clock.tick(FPS-6)

    pygame.mixer.unpause()
    screen.blit(now_location, (0, 0))
    screen.blit(player_walk[direction][player_anim_count], (player_x, 360))

    keys = pygame.key.get_pressed()
    is_moving = False

    if pass_flag is False and now_location == room_with_pass:
        funcs.enter_sign(
            screen, font, 'Надо не забыть взять пропуск', (450, 100), color=(255, 255, 255))

    if keys[pygame.K_ESCAPE]:
        pygame.mixer.pause()
        funcs.main_menu(screen, WIDTH, HEIGHT, font, True)
        pygame.mixer.unpause()

    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= PLAYER_SPEED
        direction = 'left'
        is_moving = True
        if not walk_channel.get_busy():
            walk_channel.play(step_sound)

    elif keys[pygame.K_RIGHT] and player_x < WALL:
        player_x += PLAYER_SPEED
        direction = 'right'
        is_moving = True
        if not walk_channel.get_busy():
            walk_channel.play(step_sound)

    if keys[pygame.K_SPACE] and now_location == room_with_pass and pass_flag is False and 500 < player_x < 700:
        pass_flag = True
        now_location = room

    if keys[pygame.K_SPACE] and now_location == rtf and 450 < player_x < 700:
        if pass_flag:
            bg_channel.stop()
            funcs.quiz_game(screen, WIDTH, HEIGHT)
        else:
            funcs.enter_sign(
                screen, font, 'Блин, кажется я забыл свой пропуск в общаге', (player_x, 300))

    if keys[pygame.K_SPACE] and player_x > 1000 and now_location in [room, room_with_pass]:
        wooden_door_sound.play()
        funcs.new_scene(screen, "Улица")
        player_x = 0
        now_location = street
        direction = 'right'

    elif keys[pygame.K_SPACE] and player_x < 200 and now_location == street:
        wooden_door_sound.play()
        funcs.new_scene(screen, 'Дом')
        player_x = WALL
        if pass_flag:
            now_location = room
        else:
            now_location = room_with_pass
        direction = 'left'

    elif keys[pygame.K_SPACE] and player_x > 900 and now_location == bus_stop:
        bus_stop_sound.play()
        funcs.new_scene(screen, 'Спустя час')
        direction = 'left'
        screen.blit(now_location, (0, 0))
        screen.blit(player_walk['left'][player_anim_count], (900, 360))
        pygame.display.update()
        pygame.time.delay(2000)
        funcs.new_scene(screen, 'Еще один час спустя')
        screen.blit(now_location, (0, 0))
        screen.blit(player_walk['left'][player_anim_count], (900, 360))
        pygame.display.update()
        pygame.time.delay(2000)
        bus_sound.play()
        funcs.new_scene(screen, 'когда-нибудь он приедет')
        player_x = 900
        now_location = bus_stop_with_bus

    elif keys[pygame.K_SPACE] and player_x == 500 and now_location == bus_stop_with_bus:
        bg_channel.fadeout(2000)
        funcs.new_scene(
            screen, 'Автобус оказался забит, "доживи" до своей остановки')
        res = funcs.bus_minigame(screen, clock, FPS)
        if res:
            now_location = rtf

    elif player_x > WALL-1 and now_location == street:
        funcs.new_scene(screen, "Автобусная остановка")
        player_x = 100
        now_location = bus_stop
        direction = 'right'

    elif player_x < 10 and now_location == bus_stop:
        funcs.new_scene(screen, 'Улица')
        player_x = WALL-50
        now_location = street
        direction = 'left'

    if is_moving:
        if player_anim_count == 7:
            player_anim_count = 0
        else:
            player_anim_count += 1
    else:
        player_anim_count = 7

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()

    if player_x > 1000 and now_location == room:
        funcs.enter_sign(
            screen, font, 'Нажмите пробел для выхода на улицу', (530, 200))

    if player_x < 200 and now_location == street:
        funcs.enter_sign(screen, font, 'Нажмите пробел для входа в дом',
                         (300, 100), color=(173, 162, 144))

    if player_x > 900 and now_location == bus_stop:
        funcs.enter_sign(
            screen, font, 'Нажмите пробел чтобы ждать автобус', (530, 200), color=(255, 255, 255))

    if now_location == bus_stop_with_bus:
        if player_x < 500:
            player_x = 500
        if player_x == 500:
            funcs.enter_sign(
                screen, font, 'Нажмите пробел чтобы сесть в автобус', (300, 100), color=(255, 255, 255))
    if now_location == rtf and 450 < player_x < 700:
        funcs.enter_sign(
            screen, font, 'Нажмите пробел чтобы начать тест', (300, 200))
    clock.tick(FPS)
    if not bg_channel.get_busy():
        bg_channel.play(bg_sound)
    pygame.display.update()
