import time
from classes import Game, Player

game = Game()

complex_player = Player("BenchmarkPlayer1", "NA-E", 500, 10, 5000)
simple_player = Player("benchmarkPlayer2", "NA-E", 5, 1, 125)


start = time.perf_counter()

complex_player.ready_up(game)

end = time.perf_counter()

print(f"Complex execution time: {(end - start) * 1000:.3f} ms")

start = time.perf_counter()

simple_player.ready_up(game)

end = time.perf_counter()

print(f"Simple execution time: {(end - start) * 1000:.3f} ms")