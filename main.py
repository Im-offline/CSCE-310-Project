from classes import Player
from classes import Game

game = Game()

p1 = Player("Im_offline", "NA-E", 200, 30, 3102)
p2 = Player('Im_online', 'NA-E', 9, 8, 850)
p3 = Player("VortexKing", "NA-E", 12, 1, 103)
p4 = Player('bad name', 'Asia')

p1.ready_up(game)

p2.ready_up(game)