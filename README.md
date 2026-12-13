# Matchmaking Simulator

## Overview

This project simulates an online multiplayer game's matchmaking system using two different algorithms:

1. **Greedy Matchmaking Algorithm**
   - Used for newer players (10 or fewer matches played).
   - Selects the players with the closest MMR values to the requesting player.
   - Continues until a 10-player lobby is formed.

2. **Merge Sort + Binary Search Matchmaking Algorithm**
   - Used for experienced players (more than 10 matches played).
   - Sorts available players by MMR using Merge Sort.
   - Uses Binary Search to locate players near the requesting player's MMR.
   - Selects up to 9 players within ±100 MMR.

After a lobby is formed, the system randomly creates two teams, simulates a match, and updates player ratings.

---

## Project Structure

```text
project_root/
│
├── main.py
│
├── classes/
│   ├── __init__.py
│   ├── player.py
│   └── game_logic.py
│
├── data/
│   ├── NA-E.csv
│   ├── NA-W.csv
│   ├── Asia.csv
│   └── ...
│
└── README.md
```

---

## Requirements

### Software

- Python 3.10 or newer

### Dependencies

This project requires:

- pandas

---

## Data Files

Player information is loaded from CSV files stored in the `data` directory.

The file name must match the player's matchmaking region.

Example:

```text
data/NA-E.csv
```

### Required Columns

```csv
username,match_making_region,matches_played,rank,mmr
```

### Example Record

```csv
username,match_making_region,matches_played,rank,mmr
Player1,NA-E,12,3,500
```

At least 10 valid players must exist in a regional dataset to create a full match.

---

## Running the Program

Execute:

```bash
python main.py
```

or

```bash
python3 main.py
```

### Current Main Program

```python
from classes import Player
from classes import Game

game = Game()

p1 = Player("Im_offline", "NA-E", 500, 84, 8495)
p2 = Player('Im_online', 'NA-E', 9, 8, 850)
p3 = Player("VortexKing", "NA-E", 12, 1, 103)
p4 = Player('bad name', 'Asia')

p1.ready_up(game)
```

This creates a player and queues them for matchmaking.

---

## Reproducing Runtime Experiments

A benchmarking script can be used to measure the execution time of the matchmaking algorithms.

Run:

```bash
python benchmark.py
```

The benchmark uses Python's `time.perf_counter()` function to measure the execution time of a matchmaking request.

Example output:

```text
Greedy runtime: 25.3 ms
Complex runtime: 112.4 ms
```

The datasets used during development contained up to 40,000 synthetic player records per matchmaking region. Runtime measurements reported in the project report were collected using datasets ranging from 1,000 to 80,000 players and averaged across multiple trials.

---

## Matchmaking Algorithms

### Greedy Matchmaking

Used when:

```python
matches_played <= 10
```

Process:

1. Load all available players from the regional CSV file.
2. Find the player whose MMR is closest to the requesting player's MMR.
3. Add that player to the lobby.
4. Repeat until the lobby contains 10 players.

#### Time Complexity

For each selected player, the algorithm scans the available player list.

Expected complexity:

```text
O(n)
```

where:

- n = number of available players

---

### Merge Sort + Binary Search Matchmaking

Used when:

```python
matches_played > 10
```

Process:

1. Load all players from the regional CSV file.
2. Remove the requesting player from the candidate pool if present.
3. Sort players by MMR using Merge Sort.
4. Use Binary Search to find the requesting player's approximate position.
5. Search outward from that position.
6. Select up to 9 players within ±100 MMR.

#### Time Complexity

| Operation | Complexity |
|------------|------------|
| Merge Sort | O(n log n) |
| Binary Search | O(log n) |
| Neighbor Selection | O(k) |

Overall complexity:

```text
O(n log n)
```

---

## Match Simulation

Once a lobby is created:

1. Players are divided into two teams of five.
2. Average team MMR is calculated.
3. A winner is chosen randomly.
4. Winning players gain MMR.
5. Losing players lose MMR.
6. The lobby is cleared for the next match.

Example output:

```text
Maximum MMR difference = 95
Team 1 Average MMR: 503.20
Team 2 Average MMR: 499.80

Starting Game...

Team 1 wins!
```

---

## Development Testing

A separate development test script was used during implementation to verify matchmaking behavior.

The script:

- Loaded player data from existing CSV files.
- Forced a player into the Greedy algorithm path.
- Verified a full lobby could be created.
- Forced a player into the Merge Sort/Binary Search path.
- Verified matched players were selected from the correct MMR range.

This script was used for functional testing during development and is not part of the final application workflow.

---

## Performance Evaluation

Performance testing was conducted as part of the project report.

### Dataset

Synthetic player datasets were generated for testing. Input sizes included:

- 1,000 players
- 2,500 players
- 5,000 players
- 10,000 players
- 20,000 players
- 40,000 players
- 80,000 players

Each algorithm was tested using five trials per dataset size, and the average runtime was recorded.

### Runtime Results

| Input Size | Greedy (ms) | Divide and Conquer (ms) |
|------------|------------|------------|
| 1,000 | 0.685 | 1.366 |
| 2,500 | 1.505 | 3.759 |
| 5,000 | 2.934 | 8.872 |
| 10,000 | 6.689 | 21.766 |
| 20,000 | 12.473 | 42.595 |
| 40,000 | 25.053 | 112.374 |
| 80,000 | 50.416 | 234.741 |

### Results

The Greedy algorithm consistently ran faster than the Divide-and-Conquer implementation.

This aligns with the theoretical time complexities:

- Greedy Matchmaking: Θ(n)
- Merge Sort + Binary Search Matchmaking: Θ(n log n)

Although the Divide-and-Conquer algorithm is slower for a single matchmaking request due to the sorting step, maintaining a continuously sorted player pool could improve scalability for repeated matchmaking requests.

---

## Classes

### Player

Represents an individual player.

#### Attributes

```python
username
match_making_region
matches_played
rank
mmr
```

#### Key Methods

```python
ready_up()
update_name()
update_region()
update_matches_played()
update_rank()
update_mmr()
print_stats()
```

---

### Game

Handles matchmaking and match simulation.

#### Key Methods

```python
queue_player()
_matchmake_simple()
_matchmake_complex()
_mergeSort()
_binary_search()
_find_match_players()
play()
print_players()
```

---

## Notes

- A full match requires 10 players.
- The complex algorithm only matches players within ±100 MMR of the requesting player.
- Match outcomes are randomized.
- Team assignment is randomized.
- Player data is loaded directly from CSV files during matchmaking.
- The project demonstrates and compares two different matchmaking strategies for large player populations.