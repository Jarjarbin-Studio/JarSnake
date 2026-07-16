from jarengine.games import JEGame
from jarengine.resources import JEFont, JESound, JEMusic

def load_resources(game: JEGame):
    game.resources.font.add(JEFont("Default", "Nasalization.otf", 20))
    game.resources.sound.add(JESound("Eat", "pop.mp3"))
    game.resources.music.add(JEMusic("8bit", "8bit.mp3"))
