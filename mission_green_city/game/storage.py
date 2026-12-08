from game.player import Player
from game.routes import get_challenges


def save_game(player):
    try:
        with open("save.txt", "w", encoding="utf-8") as file:
            file.write(player.name + "\n")
            file.write(str(player.age) + "\n")
            file.write(player.route + "\n")
            file.write(str(player.stage) + "\n")
            file.write(str(player.score) + "\n")
        print("Game saved successfully.")
    except OSError:
        print("Could not save your game.")


def load_game():
    try:
        with open("save.txt", "r", encoding="utf-8") as file:
            data = file.read().splitlines()
        if len(data) != 5:
            raise ValueError("Invalid save")
        name = data[0]
        age = int(data[1])
        route = data[2]
        stage = int(data[3])
        score = int(data[4])
        if not name or not 12 <= age <= 120:
            raise ValueError("Invalid player")
        if route not in ["", "Forest", "Water", "Energy"]:
            raise ValueError("Invalid route")
        if not 0 <= stage <= 3 or not 0 <= score <= stage * 10:
            raise ValueError("Invalid progress")
        if route == "" and stage != 0:
            raise ValueError("Invalid stage")
        player = Player(name, age)
        player.route = route
        player.stage = stage
        player.score = score
        
        if route != "":
            challenges = get_challenges(route)
            for i in range(stage):
                player.inventory.append(challenges[i][3])
        print("Saved game loaded.")
        return player
    except FileNotFoundError:
        print("No saved game found.")
    except (ValueError, OSError):
        print("The save file could not be loaded.")
    return None
