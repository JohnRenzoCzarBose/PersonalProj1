import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
GAMES_FILE = os.path.join(DATA_DIR, "games.json")

def load_games():
    if os.path.exists(GAMES_FILE):
        with open(GAMES_FILE, "r") as file:
            try:
                games = json.load(file)

                if isinstance(games, list):
                    valid_games = []
                    seen_ids = []

                    required_fields = ["id", "title", "platform", "genre", "status"]

                    expected_types = {
                        "id": int,
                        "title": str,
                        "platform": str,
                        "genre": str,
                        "status": str
                    }

                    allowed_statuses = ["Backlog", "Playing", "Completed", "Dropped"]

                    for game in games:
                        if isinstance(game, dict):

                            is_valid = True

                            for field in required_fields:
                                if field not in game:
                                    print(f"Missing field: {field}")
                                    is_valid = False
                            if is_valid:
                                for field, expected_type in expected_types.items():
                                    if field == "id":
                                        if type(game[field]) is not int or game[field] <= 0:
                                            print("Invalid ID! ID must be a positive integer.")
                                            is_valid = False

                                    elif not isinstance(game[field], expected_type):
                                        print(f"Invalid type for {field}! Expected {expected_type.__name__}.")
                                        is_valid = False
                            if is_valid:
                                if game["status"] not in allowed_statuses:
                                    print(f"Invalid status: {game['status']}")
                                    is_valid = False
                            if is_valid:
                                            if game["id"] in seen_ids:
                                                print(f"Duplicate ID found: {game['id']}")
                                                is_valid = False
                                            else:
                                                seen_ids.append(game["id"])
                            if is_valid:
                                valid_games.append(game)
                            else:
                                print("Invalid game entry! Game rejected.")

                        else:
                            print("Invalid game entry! Expected a dictionary.")

                    save_games(valid_games)

                    return valid_games

                else:
                    print("Invalid data format! Expected a list.")
                    return []

            except json.JSONDecodeError:
                print("Invalid or empty JSON file.")
                return []
    else:
        return []

def save_games(games):
    with open(GAMES_FILE, "w") as file:
        json.dump(games, file, indent=4)

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_game_status(current_status=None):
    statuses = ["Backlog", "Playing", "Completed", "Dropped"]

    while True:
        print("\n===== GAME STATUS =====")

        for i, status in enumerate(statuses, 1):
            print(f"{i}. {status}")

        if current_status:
            print(f"Current Status: {current_status}")

        print("Type CANCEL to cancel.")

        choice = input("Select game status (1-4): ").strip()

        if choice.upper() == "CANCEL":
            return None

        if choice in ["1", "2", "3", "4"]:
            return statuses[int(choice) - 1]

        print("\nInvalid selection! Please choose 1-4 or CANCEL.")

def get_valid_input(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty! Please try again.")

def main():
    games = load_games()

    while True:
        clear_terminal()

        print("\n============ Backlog Game Tracker ============")
        print("1.) Add Game")
        print("2.) View All Games")
        print("3.) Update Game")
        print("4.) Remove Game")
        print("5.) Exit")
        print("==============================================")

        choice = input("Enter your Choice (1-5): ")

        if choice == "1":
            print("\nAdding Game")

            title = get_valid_input("Enter game title: ")
            platform = get_valid_input("Enter platform: ")
            genre = get_valid_input("Enter genre: ")
            status = get_game_status()

            if status is None:
                print("\nGame addition cancelled.")
                input("\nPress Enter to continue...")
                continue

            used_ids = [game["id"] for game in games]

            new_id = 1

            while new_id in used_ids:
                new_id += 1

            game = {
                "id": new_id,
                "title": title,
                "platform": platform,
                "genre": genre,
                "status": status
            }

            games.append(game)
            save_games(games)

            print("\nGame added successfully!")
            print(f"Game ID: {game['id']}")
            input("\nPress Enter to continue...")


        elif choice == "2":
            if not games:
                print("\nNo games found.")
            else:
                print("\n============ Viewing All Games ============")

                for game in games:
                    print(f"ID: {game['id']}")
                    print(f"Title: {game['title']}")
                    print(f"Platform: {game['platform']}")
                    print(f"Genre: {game['genre']}")
                    print(f"Status: {game['status']}")
                    print("--------------------------------------------")

                print("============================================")

            input("\nPress Enter to continue...")


        elif choice == "3":
            if not games:
                print("\nNo games available to update.")
                input("\nPress Enter to continue...")
                continue

            print("\n===== AVAILABLE GAMES =====")

            for game in games:
                print(f"{game['id']}. {game['title']}")
                print(f"   Platform: {game['platform']}")
                print(f"   Genre: {game['genre']}")
                print(f"   Status: {game['status']}")
                print("---------------------------")

            print("0. Cancel Update")

            while True:
                try:
                    game_id = input(
                        "\nEnter the game ID you want to update (0 to cancel): "
                    )

                    if game_id == "0":
                        print("\nUpdate cancelled.")
                        break

                    game_id = int(game_id)

                except ValueError:
                    print("Invalid selection! Please enter a number.")
                    continue

                selected_game = None

                for game in games:
                    if game["id"] == game_id:
                        selected_game = game
                        break

                if selected_game is None:
                    print("Game not found! Please select a valid game ID.")
                    continue

                print("\n===== UPDATE GAME =====")
                print("Leave blank to keep the current value.")
                print("Type CANCEL at any time to cancel the update.")

                original_game = selected_game.copy()

                print(f"\nCurrent Title: {selected_game['title']}")
                new_title = input("Enter new title: ")

                if new_title.strip().upper() == "CANCEL":
                    print("\nUpdate cancelled.")
                    break

                if new_title.strip():
                    selected_game["title"] = new_title

                print(f"\nCurrent Platform: {selected_game['platform']}")
                new_platform = input("Enter new platform: ")

                if new_platform.strip().upper() == "CANCEL":
                    selected_game.update(original_game)
                    print("\nUpdate cancelled. No changes were saved.")
                    break

                if new_platform.strip():
                    selected_game["platform"] = new_platform

                print(f"\nCurrent Genre: {selected_game['genre']}")
                new_genre = input("Enter new genre: ")

                if new_genre.strip().upper() == "CANCEL":
                    selected_game.update(original_game)
                    print("\nUpdate cancelled. No changes were saved.")
                    break

                if new_genre.strip():
                    selected_game["genre"] = new_genre

                print(f"\nCurrent Status: {selected_game['status']}")
                print("Select a new status below.")

                new_status = get_game_status(selected_game['status'])

                if new_status is None:
                    selected_game.update(original_game)
                    print("\nUpdate cancelled. No changes were saved.")
                    break

                selected_game["status"] = new_status
                save_games(games)

                print("\n===== UPDATE SUCCESSFUL =====")
                print("Game details have been updated successfully!")
                print(f"ID: {selected_game['id']}")
                print(f"Title: {selected_game['title']}")
                print(f"Platform: {selected_game['platform']}")
                print(f"Genre: {selected_game['genre']}")
                print(f"Status: {selected_game['status']}")

                break

            input("\nPress Enter to continue...")


        elif choice == "4":
            print("\nSelect Game to Remove")

            if not games:
                print("No games available to remove.")
            else:
                for game in games:
                    print(f"{game['id']}. {game['title']}")

                print("0. Cancel")

                try:
                    game_id = int(input("\nEnter Game ID to remove: "))

                    if game_id == 0:
                        print("\nRemoval cancelled.")
                    else:
                        selected_game = None

                        for game in games:
                            if game["id"] == game_id:
                                selected_game = game
                                break

                        if selected_game:
                            print("\n===== CONFIRM GAME REMOVAL =====")
                            print(f"Game: {selected_game['title']}")
                            print(f"Platform: {selected_game['platform']}")

                            confirmation = input(
                                "\nAre you sure you want to remove this game? (Y/N): "
                            ).strip().upper()

                            if confirmation == "Y":
                                games.remove(selected_game)
                                save_games(games)
                                print("\nGame removed successfully!")

                            elif confirmation == "N":
                                print("\nGame removal cancelled.")

                            else:
                                print("\nInvalid confirmation. Game was not removed.")

                        else:
                            print("\nGame not found!")

                except ValueError:
                    print("\nInvalid selection! Please enter a number.")

            input("\nPress Enter to continue...")


        elif choice == "5":
            clear_terminal()
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select 1-5.")
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
