from game.player import create_player
from game.routes import choose_option, play_mission
from game.storage import save_game, load_game


def show_title():
    print("=" * 40)
    print("           MISSION GREEN CITY")
    print("=" * 40)
    print("The city needs your help!")
    print("Restore nature, clean water or clean energy.")


def show_help():
    print("\n--- HOW TO PLAY ---")
    print("Start a new game and enter your name and age.")
    print("Choose one of three environmental missions.")
    print("Complete three challenges to win the game.")
    print("Correct choices earn 10 points and an item.")
    print("Wrong choices lose up to 2 points. You can retry.")
    print("Return to the menu to save your progress.")
    print("Starting a new game replaces your active player.")
    print("Saving overwrites the previous save file.")


def main():
    show_title()
    player = None
    
    while True:
        print("\n--- MAIN MENU ---")
        choice = choose_option([
            "New game", "Continue mission", "Load game",
            "Save game", "Player status", "Help", "Exit"
        ])
        if choice == 1:
            if player is not None:
                if input("Replace active game? (y/n): ").lower() != "y":
                    continue
            player = create_player()
            play_mission(player)
        elif choice == 2:
            if player is None:
                print("Start or load a game first.")
            else:
                play_mission(player)
        elif choice == 3:
            if player is not None:
                if input("Replace active game? (y/n): ").lower() != "y":
                    continue
            loaded_player = load_game()
            if loaded_player is not None:
                player = loaded_player
        elif choice == 4:
            if player is not None:
                save_game(player)
            else:
                print("There is no active game to save.")
        elif choice == 5:
            if player is not None:
                player.show_status()
            else:
                print("Start a game first.")
        elif choice == 6:
            show_help()
        elif choice == 7:
            print("Thank you for playing!")
            break


if __name__ == "__main__":
    main()
