class Player:
    """
    Represents an individual player in the matchmaking system.
    Stores account information, matchmaking region, ranking data, and hidden MMR
    """

    def __init__(self, username: str, match_making_region: str = 'NA-W', matches_played: int = 0, rank: int = 0, mmr: int = 0):
        self.username = username
        self.match_making_region = match_making_region
        self.matches_played = matches_played
        self.rank = rank
        self.mmr = mmr

    def __repr__(self):
        #pretty print function used in some areas by the game object
        return (
            f"Player(username={self.username!r}, "
            f"region={self.match_making_region!r}, "
            f"matches={self.matches_played}, "
            f"rank={self.rank}, "
            f"mmr={self.mmr})"
        )

    def print_stats(self):
        #display all the player's stats
        print("username = " + self.username)
        print("matchmaking region = " + self.match_making_region)
        print("matches played = " + str(self.matches_played))
        print("rank = " + str(self.rank))
        print("mmr = " + str(self.mmr))
        print()

    def update_name(self, new_username):
        self.username = new_username

    def update_region(self, new_region):
        self.match_making_region = new_region

    def update_matches_played(self):
        self.matches_played += 1

    def update_rank(self, new_rank):
        self.rank = new_rank

    def update_mmr(self, mmr):
        self.mmr += mmr

    def ready_up(self, game):
        """
        Passthrough method to add this player to the 
        queue managed by the Game class.
        This exists instead of directly passing the player into the
        queue because in real life the player is the one that
        adds themselves to the queue, not the game.
        """
        game.queue_player(self)