from jarengine import init, quit, JEKey_Up, JEKey_Down, JEKey_Left, JEKey_Right
from jarengine.entity import JEEntity

from sources.entities import create_music, create_snake_head, create_snake_segment, create_apple, spawn_apple, create_texts
from sources.game import get_game, add_systems, register_events
from sources.resource import load_resources

CELL_SIZE = 20
GRID_W = 800 // CELL_SIZE
GRID_H = 600 // CELL_SIZE

direction = (1, 0)
next_direction = (1, 0)

move_timer = 0.0
move_delay = 0.12

WRAP_BORDER = True

score = 0
history = []
snake_body: list[JEEntity]

# --------------------
# Init engine & snake game
# --------------------
init("/home/jarjarbin/Desktop/python/JarEngine-Games/JarSnake/")

snake = get_game()
add_systems(snake)
register_events(snake)

load_resources(snake)

create_music(snake)
snake_head = create_snake_head(snake, CELL_SIZE)
snake_body = [create_snake_segment(snake, (400, 300), CELL_SIZE) for _ in range(3)]
apple = create_apple(snake, CELL_SIZE)
score_text, fps_text = create_texts(snake)

spawn_apple(snake, CELL_SIZE, (GRID_W, GRID_H))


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
            snake.close()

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

    if snake.is_key_down(JEKey_Up):
        next_direction = (0, -1)
    elif snake.is_key_down(JEKey_Down):
        next_direction = (0, 1)
    elif snake.is_key_down(JEKey_Left):
        next_direction = (-1, 0)
    elif snake.is_key_down(JEKey_Right):
        next_direction = (1, 0)


# --------------------
# Snake update
# --------------------
def update_snake():
    global move_timer, direction, history, score

    move_timer += snake.dt
    if move_timer < move_delay:
        return

    move_timer = 0.0

    if not is_opposite(next_direction, direction):
        direction = next_direction

    head = snake_head.get_position()

    new_pos = (head.x + direction[0] * CELL_SIZE, head.y + direction[1] * CELL_SIZE)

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
        snake.close()
        return

    # --------------------
    # Apple collision
    # --------------------
    if check_collision():
        score += 1

        snake_head.play_sound()

        tail_index = len(snake_body)
        if tail_index < len(history):
            snake_body.append(create_snake_segment(snake, history[tail_index], CELL_SIZE))
        else:
            snake_body.append(create_snake_segment(snake, history[-1], CELL_SIZE))

        spawn_apple(snake, CELL_SIZE, (GRID_W, GRID_H))


# --------------------
# GAME REFRESH
# --------------------
snake.refresh()

# --------------------
# Main loop
# --------------------
while snake.is_open:
    handle_input()
    update_snake()

    score_text.set_text(f"Score: {score}")
    fps_text.set_text(f"FPS: {int(snake.clock.fps)}")

    snake.wdw.fill((0, 0, 0))

    snake.update()
    snake.display()

# --------------------
# SHUTDOWN
# --------------------
quit()
