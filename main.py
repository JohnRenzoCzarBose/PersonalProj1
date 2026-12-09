
import os

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')


def main():
    games = []
    next_id = 1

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

            title = input("Enter game title: ")
            platform = input("Enter platform: ")
            genre = input("Enter genre: ")
            status = input("Enter status: ")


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

                # Store original values in case the user cancels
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
                new_status = input("Enter new status: ")

                if new_status.strip().upper() == "CANCEL":
                    selected_game.update(original_game)
                    print("\nUpdate cancelled. No changes were saved.")
                    break

                if new_status.strip():
                    selected_game["status"] = new_status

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
                            games.remove(selected_game)
                            print("\nGame removed successfully!")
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
