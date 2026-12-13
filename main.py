from classes import Player
from classes import Game

game = Game()

#sample players used to test matchmaking system
p1 = Player("Im_offline", "NA-E", 500, 84, 8495)
p2 = Player('Im_online', 'NA-E', 9, 8, 850)
p3 = Player("VortexKing", "NA-E", 12, 1, 103)
p4 = Player('bad name', 'Asia')

p1.ready_up(game)