#in order to run this file from main, change 'from player' to 'from classes'
from classes import Player
from pathlib import Path
import pandas as pd
from collections import deque

ROOT = Path(__file__).resolve().parent.parent

class Game:
    def __init__(self):
        self.players: list[Player] = []

    def queue_player(self, player: Player):
        self.players.append(player)

        if player.matches_played <= 10:
            print('Simple')
            self.matchmake_simple(player.match_making_region)
        else:
            print('Complex')
            self.matchmake_complex(player.match_making_region)

    def matchmake_simple(self, match_making_region):
        #Greedy algorithm
        
        df = pd.read_csv(ROOT/"data/" / f"{match_making_region}.csv")
        df.columns = df.columns.str.strip().str.strip('"\'')

        available_players = [Player(**row) for row in df.to_dict(orient = 'records')]
        playerOne = self.players[0]

        while len(self.players) < 10:

            best_player = None
            smallest_gap = float('inf')

            for p in available_players:
                gap = abs(p.mmr - playerOne.mmr)

                if gap < smallest_gap:
                    smallest_gap = gap
                    best_player = p

            self.players.append(best_player)
            available_players.remove(best_player)

        self.play()

    def merge(self, list, left, mid, right):
        n1 = mid - left + 1
        n2 = right - mid

        L = [0] * n1
        R = [0] * n2

        for i in range(n1):
            L[i] = list[left + i]
        for j in range(n2):
            R[j] = list[mid + 1 + j]
        
        i = 0  
        j = 0  
        k = left  

        while i < n1 and j < n2:
            if L[i].mmr <= R[j].mmr:
                list[k] = L[i]
                i += 1
            else:
                list[k] = R[j]
                j += 1
            k += 1

        while i < n1:
            list[k] = L[i]
            i += 1
            k += 1

        while j < n2:
            list[k] = R[j]
            j += 1
            k += 1

    def mergeSort(self, list, left, right):
        if left < right:
            mid = (left + right) // 2

            self.mergeSort(list, left, mid)
            self.mergeSort(list, mid + 1, right)
            self.merge(list, left, mid, right)

    def binary_search(self, players, target_mmr):

        low = 0
        high = len(players) - 1

        while low <= high:

            mid = (low + high) // 2

            if players[mid].mmr == target_mmr:
                return mid

            elif players[mid].mmr < target_mmr:
                low = mid + 1

            else:
                high = mid - 1

        return low
    
    def find_match_players(self, sorted_players, player):
        MAX_DIFFERENCE = 100

        idx = self.binary_search(sorted_players, player.mmr)

        selected = []

        left = idx - 1
        right = idx + 1

        while len(selected) < 10:
            if left < 0 and right >= len(sorted_players):
                break

            elif left < 0:
                if abs(sorted_players[right].mmr - player.mmr) <= MAX_DIFFERENCE:
                    selected.append(sorted_players[right])
                right += 1

            elif right >= len(sorted_players):
                if abs(sorted_players[left].mmr - player.mmr) <= MAX_DIFFERENCE:
                    selected.append(sorted_players[left])
                left -= 1

            else:

                left_gap = abs(sorted_players[left].mmr - player.mmr)
                right_gap = abs(sorted_players[right].mmr - player.mmr)

                if left_gap > MAX_DIFFERENCE and right_gap > MAX_DIFFERENCE:
                    break

                if left_gap <= right_gap:
                    if left_gap <= MAX_DIFFERENCE:
                        selected.append(sorted_players[left])
                    left -= 1
                else:
                    if right_gap <= MAX_DIFFERENCE:
                        selected.append(sorted_players[right])
                    right += 1

        if len(selected) < 10:
            print("\033[31mNot enough players for full match!\033[0m")
        return selected
    
    def matchmake_complex(self, match_making_region):
        # Uses a combination of merge sort and binary search to find 9 players
        # within +- 100 mmr of player one.
        df = pd.read_csv(ROOT/"data/" / f"{match_making_region}.csv")
        df.columns = df.columns.str.strip().str.strip('"\'')        
        
        playerOne = self.players[0]
        available_players = [Player(**row) for row in df.to_dict(orient = 'records')]
        available_players = [p for p in available_players if p.username != playerOne.username]
        
        self.mergeSort(available_players, 0, (len(available_players) - 1))

        matched_players = self.find_match_players(available_players, playerOne)
        
        self.players.extend(matched_players)

        self.play()

    def play(self):
        print(self.players)

    def print_players(self):
        print(self.players)

    def clear(self):
        self.players = []