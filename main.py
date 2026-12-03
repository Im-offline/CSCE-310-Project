from classes import Player
from classes import Game

game = Game()

p1 = Player("me")
p2 = Player('you', 'NA-E')
p3 = Player("VortexKing", "NA-E", 12, 1, 103)
p4 = Player('bad name', 'Asia')

p2.ready_up(game)

p3.ready_up(game)