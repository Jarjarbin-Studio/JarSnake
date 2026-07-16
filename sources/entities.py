import random

from jarengine import JETrue
from jarengine.entity import JEEntity, Audios, Transforms, Graphics
from jarengine.games import JEGame


def create_music(game: JEGame):
    music_entity = JEEntity(name="music")
    Audios.JEMusicComponent(music_entity, game.resources.music.get(name="8bit"))
    game.add_entity(music_entity)

    music_entity.set_music_volume(20)
    music_entity.play_music(-1)


def create_snake_head(game: JEGame, cell_size: int) -> JEEntity:
    snake_head = JEEntity(name="snake_head")

    Transforms.JEPositionComponent(snake_head, (400, 300))
    Transforms.JEVelocityComponent(snake_head, (0, 0))
    Transforms.JESizeComponent(snake_head, (cell_size, cell_size))
    Graphics.JEColorComponent(snake_head, (0, 255, 0, 255))
    Graphics.JELayerComponent(snake_head, 10)
    Audios.JESoundComponent(snake_head, game.resources.sound.get(name="Eat"))
    game.add_entity(snake_head)

    snake_head.set_sound_volume(50)

    return snake_head


def create_snake_segment(game: JEGame, pos: tuple[int, int], cell_size: int) -> JEEntity:
    seg = JEEntity(name="snake_body")

    Transforms.JEPositionComponent(seg, pos)
    Transforms.JESizeComponent(seg, (cell_size, cell_size))
    Graphics.JEColorComponent(seg, (0, 180, 0, 255))
    Graphics.JELayerComponent(seg, 5)
    game.add_entity(seg, refresh=JETrue)

    game.refresh()

    return seg


def create_apple(game: JEGame, cell_size: int) -> JEEntity:
    apple = JEEntity(name="apple")

    Transforms.JEPositionComponent(apple, (200, 200))
    Transforms.JESizeComponent(apple, (cell_size, cell_size))
    Graphics.JEColorComponent(apple, (255, 0, 0, 255))
    Graphics.JELayerComponent(apple, 1)
    game.add_entity(apple)

    return apple


def spawn_apple(game: JEGame, cell_size: int, grid_size: tuple[int, int]):
    x = random.randint(0, grid_size[0] - 1) * cell_size
    y = random.randint(0, grid_size[1] - 1) * cell_size
    game.entities.get(name="apple").set_position((x, y))


def create_texts(game: JEGame) -> tuple[JEEntity, JEEntity]:
    score_text = JEEntity(name="score_text")

    Transforms.JEPositionComponent(score_text, (10, 10))
    Graphics.JELayerComponent(score_text, 100)
    Graphics.JETextComponent(score_text, "Score: 0")
    Graphics.JEFontComponent(score_text, game.resources.font.get(name="Default"))
    game.add_entity(score_text)

    fps_text = JEEntity(name="fps_text")

    Transforms.JEPositionComponent(fps_text, (10, 40))
    Graphics.JELayerComponent(fps_text, 100)
    Graphics.JETextComponent(fps_text, "FPS: 0")
    Graphics.JEFontComponent(fps_text, game.resources.font.get(name="Default"))
    game.add_entity(fps_text)

    return score_text, fps_text
