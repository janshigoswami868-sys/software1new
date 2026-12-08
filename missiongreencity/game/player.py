
class Player:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.score = 0
        self.inventory = []
        self.route = ""
        self.stage = 0

    def show_status(self):
        print("\n--- PLAYER STATUS ---")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Score:", self.score)
        print("Route:", self.route or "Not selected")
        print("Challenges completed:", self.stage, "/ 3")
        print("Inventory:", ", ".join(self.inventory) or "Empty")


def create_player():
    name = input("Enter your name: ").strip()
    while name == "" or "|" in name:
        name = input("Enter a valid name: ").strip()
    while True:
        age = input("Enter your age: ")
        if age.isdecimal() and len(age) <= 3:
            if 12 <= int(age) <= 120:
                return Player(name, int(age))
        print("Please enter an age between 12 and 120.")
