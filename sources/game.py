from jarengine import JETrue, JEEvtQuit, JEKey_Escape, JEKey_Delete
from jarengine.events.event import JEEventWatcher
from jarengine.events.keyboard import JEKeyWatcher
from jarengine.games import JEGame, JEWindow, Systems
from jarengine.systems import JEVector2D


def get_game() -> JEGame:
    game = JEGame(use_clock=JETrue, use_input=JETrue)
    game.set_window(JEWindow(size=JEVector2D(800, 600), fps=60, title="JarEngine - Snake Test", flags=0, depth=0, display=0, vsync=0))
    return game


def add_systems(game: JEGame):
    Systems.JEMovementSystem(game)
    Systems.JEAccelerationSystem(game)
    Systems.JERenderSystem(game)


def register_events(game: JEGame):
    game.event.add(JEEventWatcher(JEEvtQuit, lambda g, e: g.close()))

    game.event.add(JEKeyWatcher(JEKey_Escape | JEKey_Delete, lambda g, e: g.close()))
