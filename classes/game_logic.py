from classes import Player
from pathlib import Path
import pandas as pd
import random
import sys

ROOT = Path(__file__).resolve().parent.parent

class Game:
    """
    Handles matchmaking, lobby creation, team generation,
    match simulation, and MMR updates
    """
    def __init__(self):
        self.players: list[Player] = []

    def queue_player(self, player: Player):
        #add the initiating player to the current lobby
        self.players.append(player)

        #newer players use the Greedy algorithm while
        #experience players use the Merge Sort + Binary Search
        if player.matches_played <= 10:
            print('Simple')
            self._matchmake_simple(player.match_making_region)
        else:
            print('Complex')
            self._matchmake_complex(player.match_making_region)

    def _matchmake_simple(self, match_making_region):
        """
        Greedy matchmaking algorithm.
        Repeatedly select the available player with the 
        smallest MMR difference from Player One until a 
        lobby of 10 players has been formed
        """

        #load players
        df = pd.read_csv(ROOT/"data/" / f"{match_making_region}.csv")
        df.columns = df.columns.str.strip().str.strip('"\'')

        #remove Player One from available_players if they are in it
        available_players = [Player(**row) for row in df.to_dict(orient = 'records')]
        available_players = [p for p in available_players if p.username != playerOne.username]
        playerOne = self.players[0]

        if len(available_players) < 10:
            sys.exit("\033[31mMatch canceled: Not enough players\033[0m")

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

    def _merge(self, list, left, mid, right):
        """
        Merge two pre-sorted subarrays into a single
        sorted section of the list. Sorting is based on 
        player MMR
        """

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

    def _mergeSort(self, list, left, right):
        """
        Recursively divide the list into smaller
        sublists and merge them back together in 
        sorted order
        """
        
        if left < right:
            mid = (left + right) // 2

            self._mergeSort(list, left, mid)
            self._mergeSort(list, mid + 1, right)
            self._merge(list, left, mid, right)

    def _binary_search(self, players, target_mmr):
        """
        Locate the position where the target MMR exists or should
        be inserted in the sorted player list
        """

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
    
    def _find_match_players(self, sorted_players: list[Player], player: Player):
        """
        After sorting, search outwards from target player's
        MMR and select up to nine players that fall within
        the allowed range (MAX_DIFFERENCE)
        """

        MAX_DIFFERENCE = 100

        idx = self._binary_search(sorted_players, player.mmr)

        selected = []

        #two pointers to examine players on either side of the
        #target player's MMR
        left = idx - 1
        right = idx

        while len(selected) < 9:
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

                #select whichever candidate has the smallest remaining 
                #skill gap while remaining within the allowed difference
                if left_gap <= right_gap:
                    if left_gap <= MAX_DIFFERENCE:
                        selected.append(sorted_players[left])
                    left -= 1
                else:
                    if right_gap <= MAX_DIFFERENCE:
                        selected.append(sorted_players[right])
                    right += 1

        if len(selected) < 9:
            print("\033[31mNot enough players for full match!\033[0m")
        return selected
    
    def _matchmake_complex(self, match_making_region):
        # Uses a combination of merge sort and binary search to find 9 players
        # within +- 100 mmr of player one.
        df = pd.read_csv(ROOT/"data/" / f"{match_making_region}.csv")
        df.columns = df.columns.str.strip().str.strip('"\'')        
        
        playerOne = self.players[0]

        #Convert the DataFrame into a list of available players.
        available_players = [Player(**row) for row in df.to_dict(orient = 'records')]
        #Remove playerOne from the list if they are in it. 
        available_players = [p for p in available_players if p.username != playerOne.username]

        #Sort players
        self._mergeSort(available_players, 0, (len(available_players) - 1))

        #Find the relevant players
        matched_players = self._find_match_players(available_players, playerOne)

        #add all players to the lobby
        self.players.extend(matched_players)

        self.play()
    
    def _clear(self):
        #clear the lobby after each match is played
        self.players = []
    
    def play(self):
        """
        Simulate a completed matchmaking process. Players are
        split into two teams. A winner is chosen randomly, and MMR
        is adjusted based on the outcome
        """
        
        if len(self.players) < 10:
            sys.exit("\033[31mMatch canceled: Not enough players\033[0m")

        #Calculate the maximum MMR difference for the lobby
        max_mmr = max(player.mmr for player in self.players)
        min_mmr = min(player.mmr for player in self.players)
        print("Maximum MMR difference = ", (max_mmr - min_mmr))

        team1 = random.sample(self.players, k = 5)
        for p in team1:
            self.players.remove(p)
        team2 = self.players

        #Calculates the average MMR for each team
        team1_avg = sum(player.mmr for player in team1) / len(team1)
        team2_avg = sum(player.mmr for player in team2) / len(team2)
        print(f"Team 1 Average MMR: {team1_avg:.2f}")
        print(f"Team 2 Average MMR: {team2_avg:.2f} \n")

        print("Starting Game...")

        outcome = random.randint(1,2)

        if outcome == 1: #team one wins
            print("Team 1 wins!\n")
            for p in team1:
                reward = random.randint(1,5)
                print(p.username + " gained " + str(reward) + " points")
                p.update_mmr(reward)

            print()

            for p in team2:
                loss = random.randint(1,5)
                print(p.username + " lost " + str(loss) + " points")
                p.update_mmr(loss)

            print()

        if outcome == 2: #team two wins
            print("Team 2 wins!\n")
            for p in team2:
                reward = random.randint(1,5)
                print(p.username + " gained " + str(reward) + " points")
                p.update_mmr(reward)

            print()

            for p in team1:
                loss = random.randint(1,5)
                print(p.username + " lost " + str(loss) + " points")
                p.update_mmr(loss)

            print()
        
        self._clear()

    def print_players(self):
        print(self.players)