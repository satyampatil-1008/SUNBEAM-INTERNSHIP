#Create a class Player with name.
#Create a class Team that contains multiple players.Add a method to display team members.

class Player:
    def __init__(self, name):
        self.name = name


class Team(Player):
    def __init__(self):
        self.players = []

    def add_player(self, p):
        self.players.append(p)

    def display(self):
        print("Team Members:")
        for p in self.players:
            print(p.name)

p1 = Player("Rahul")
p2 = Player("Amit")
p3 = Player("Satyam")
t = Team()
t.add_player(p1)
t.add_player(p2)
t.add_player(p3)
t.display()