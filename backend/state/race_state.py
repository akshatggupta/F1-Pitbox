class RaceState:
    def __init__(self):
        self.data = {
            "lap":0,
            "leaderboard":[]
        }

    def update(self,new_data):
        self.data= new_data

    def get(self):
        return self.data

race_state = RaceState()