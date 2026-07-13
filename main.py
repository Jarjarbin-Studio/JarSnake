from jarengine import *
import random

# --------------------
# Init engine
# --------------------
init("/home/jarjarbin/Desktop/python/JarEngine-Games/JarSnake/")

# --------------------
# Game setup
# --------------------
game = Games.JEGame(use_clock=JETrue, use_input=JETrue)
game.set_window(
    Games.JEWindow(
        size=Systems.JEVector2D(800, 600),
        fps=60,
        title="JarEngine - Snake Test",
        flags=0,
        depth=0,
        display=0,
        vsync=0
    )
)

# --------------------
# Resources
# --------------------
font = Resources.JEFont("Default", "Nasalization.otf", 20)
game.ressource.font.add(font)

eat_sound = Resources.JESound("Eat", "pop.mp3")
game.ressource.sound.add(eat_sound)

music = Resources.JEMusic("8bit", "8bit.mp3")
game.ressource.music.add(music)

# --------------------
# Systems
# --------------------
Games.Systems.JEMovementSystem(game)
Games.Systems.JEAccelerationSystem(game)
Games.Systems.JERenderSystem(game)

# --------------------
# MUSIC
# --------------------
music_entity = Entities.JEEntity(name="music")
Entities.Audios.JEMusicComponent(music_entity, music)
game.add_entity(music_entity)

music_entity.set_music_volume(20)
music_entity.play_music(-1)

# --------------------
# Config
# --------------------
CELL_SIZE = 20
GRID_W = 800 // CELL_SIZE
GRID_H = 600 // CELL_SIZE

direction = (1, 0)
next_direction = (1, 0)

move_timer = 0.0
move_delay = 0.12

WRAP_BORDER = True

# --------------------
# Score
# --------------------
score = 0

# --------------------
# HISTORY (FIXED: 1 entry = 1 cell move)
# --------------------
history = []

# --------------------
# Snake head
# --------------------
snake_head = Entities.JEEntity(name="snake_head")

Entities.Transforms.JEPositionComponent(snake_head, (400, 300))
Entities.Transforms.JEVelocityComponent(snake_head, (0, 0))
Entities.Transforms.JESizeComponent(snake_head, (CELL_SIZE, CELL_SIZE))
Entities.Graphics.JEColorComponent(snake_head, (0, 255, 0, 255))
Entities.Graphics.JELayerComponent(snake_head, 10)
Entities.Audios.JESoundComponent(snake_head, eat_sound)
game.add_entity(snake_head)

snake_head.set_sound_volume(50)

# --------------------
# Snake body
# --------------------
snake_body = []

def create_segment(pos):
    seg = Entities.JEEntity(name="snake_body")

    Entities.Transforms.JEPositionComponent(seg, pos)
    Entities.Transforms.JESizeComponent(seg, (CELL_SIZE, CELL_SIZE))
    Entities.Graphics.JEColorComponent(seg, (0, 180, 0, 255))
    Entities.Graphics.JELayerComponent(seg, 5)
    game.add_entity(seg)

    snake_body.append(seg)
    game.refresh()

for _ in range(3):
    create_segment((400, 300))

# --------------------
# Apple
# --------------------
apple = Entities.JEEntity(name="apple")

Entities.Transforms.JEPositionComponent(apple, (200, 200))
Entities.Transforms.JESizeComponent(apple, (CELL_SIZE, CELL_SIZE))
Entities.Graphics.JEColorComponent(apple, (255, 0, 0, 255))
Entities.Graphics.JELayerComponent(apple, 1)
game.add_entity(apple)

def spawn_apple():
    x = random.randint(0, GRID_W - 1) * CELL_SIZE
    y = random.randint(0, GRID_H - 1) * CELL_SIZE
    apple.set_position((x, y))

spawn_apple()

# --------------------
# TEXT (Score + FPS)
# --------------------
score_text = Entities.JEEntity(name="score_text")

Entities.Transforms.JEPositionComponent(score_text, (10, 10))
Entities.Graphics.JELayerComponent(score_text, 100)
Entities.Graphics.JETextComponent(score_text, "Score: 0")
Entities.Graphics.JEFontComponent(score_text, font)
game.add_entity(score_text)


fps_text = Entities.JEEntity(name="fps_text")

Entities.Transforms.JEPositionComponent(fps_text, (10, 40))
Entities.Graphics.JELayerComponent(fps_text, 100)
Entities.Graphics.JETextComponent(fps_text, "FPS: 0")
Entities.Graphics.JEFontComponent(fps_text, font)
game.add_entity(fps_text)

# --------------------
# Helpers
# --------------------
def is_opposite(a, b):
    return a[0] == -b[0] and a[1] == -b[1]


def check_self_collision():
    head = snake_head.get_position()

    for segment in snake_body:
        seg_pos = segment.get_position()

        if head.x == seg_pos.x and head.y == seg_pos.y:
            return True

    return False


def handle_border(x, y):
    if WRAP_BORDER:
        if x < 0:
            x = (GRID_W - 1) * CELL_SIZE
        elif x >= 800:
            x = 0

        if y < 0:
            y = (GRID_H - 1) * CELL_SIZE
        elif y >= 600:
            y = 0
    else:
        if x < 0 or x >= 800 or y < 0 or y >= 600:
            game.close()

    return x, y


def check_collision():
    h = snake_head.get_position()
    a = apple.get_position()
    return h.x == a.x and h.y == a.y

# --------------------
# Input
# --------------------
def handle_input():
    global next_direction

    if game.is_key_down(JEKey_Up):
        next_direction = (0, -1)
    elif game.is_key_down(JEKey_Down):
        next_direction = (0, 1)
    elif game.is_key_down(JEKey_Left):
        next_direction = (-1, 0)
    elif game.is_key_down(JEKey_Right):
        next_direction = (1, 0)

# --------------------
# Snake update
# --------------------
def update_snake():
    global move_timer, direction, history, score

    move_timer += game.dt
    if move_timer < move_delay:
        return

    move_timer = 0.0

    if not is_opposite(next_direction, direction):
        direction = next_direction

    head = snake_head.get_position()

    new_pos = (
        head.x + direction[0] * CELL_SIZE,
        head.y + direction[1] * CELL_SIZE
    )

    new_pos = handle_border(new_pos[0], new_pos[1])
    snake_head.set_position(new_pos)

    history.insert(0, new_pos)

    max_len = len(snake_body) + 50
    if len(history) > max_len:
        history = history[:max_len]

    for i, seg in enumerate(snake_body):
        index = i + 1
        if index < len(history):
            seg.set_position(history[index])

    # --------------------
    # Self collision
    # --------------------
    if check_self_collision():
        game.close()
        return

    # --------------------
    # Apple collision
    # --------------------
    if check_collision():
        score += 1

        snake_head.play_sound()

        tail_index = len(snake_body)
        if tail_index < len(history):
            create_segment(history[tail_index])
        else:
            create_segment(history[-1])

        spawn_apple()

# --------------------
# Quit events
# --------------------
game.event.add(Events.Event.JEEventWatcher(
    JEEvtQuit,
    lambda g, e: g.close()
))

game.event.add(Events.EventKeyboard.JEKeyWatcher(
    JEKey_Escape | JEKey_Delete,
    lambda g, e: g.close()
))

# --------------------
# GAME REFRESH
# --------------------
game.refresh()

# --------------------
# Main loop
# --------------------
while game.is_open:
    handle_input()
    update_snake()

    score_text.set_text(f"Score: {score}")
    fps_text.set_text(f"FPS: {int(game.clock.fps)}")

    game.wdw.fill((0, 0, 0))

    game.update()
    game.display()

# --------------------
# SHUTDOWN
# --------------------
quit()
