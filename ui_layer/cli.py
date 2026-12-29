from service_layer import tracker_service


def show_menu() -> None:
    print("\n" + "=" * 35)
    print("       MATCH / RANK TRACKER")
    print("=" * 35)
    print("1. View all games")
    print("2. Add a new game")
    print("3. Update game rank")
    print("4. Log a new match")
    print("5. View matches & winrate")
    print("6. Export report to CSV")
    print("7. Delete a game")
    print("0. Exit")
    print("=" * 35)


def start_cli() -> None:
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            games = tracker_service.get_all_games()
            if not games:
                print("No games added yet.")
            for game in games:
                print(game)

        elif choice == "2":
            name = input("Game name: ").strip()
            genre = input("Genre: ").strip()
            current_rank = input("Current rank: ").strip()
            tracker_service.register_game(name, genre, current_rank)
            print(f"Game '{name}' added!")

        elif choice == "3":
            try:
                game_id = int(input("Game ID: "))
                new_rank = input("New rank: ").strip()
                if tracker_service.change_rank(game_id, new_rank):
                    print("Rank updated successfully!")
                else:
                    print("No game found with that ID.")
            except ValueError:
                print("Invalid ID. Please enter a whole number.")

        elif choice == "4":
            try:
                game_id = int(input("Game ID: "))
                result = input("Result (Win/Loss/Draw): ").strip().capitalize()
                if result not in ("Win", "Loss", "Draw"):
                    print("Invalid result. Choose Win, Loss, or Draw.")
                    continue
                score = input("Score / KDA: ").strip()
                note = input("Short note (optional): ").strip()
                tracker_service.register_match(game_id, result, score, note)
                print("Match saved!")
            except ValueError:
                print("Invalid ID. Please enter a whole number.")

        elif choice == "5":
            try:
                game_id = int(input("Game ID: "))
                matches = tracker_service.get_matches_by_game(game_id)
                if not matches:
                    print("No matches found for this game.")
                else:
                    winrate = tracker_service.calculate_winrate(matches)
                    print(f"\nTotal matches: {len(matches)} | Winrate: {winrate:.1f}%")
                    print("-" * 55)
                    for match in matches:
                        print(match)
            except ValueError:
                print("Invalid ID. Please enter a whole number.")

        elif choice == "6":
            file_path = tracker_service.export_matches_to_csv()
            print(f"Report exported to: {file_path}")

        elif choice == "7":
            try:
                game_id = int(input("Game ID to delete: "))
                confirm = input("This also deletes all matches for this game. Continue? (y/n): ").strip().lower()
                if confirm == "y":
                    if tracker_service.remove_game(game_id):
                        print("Game and its matches deleted!")
                    else:
                        print("No game found with that ID.")
                else:
                    print("Deletion cancelled.")
            except ValueError:
                print("Invalid ID. Please enter a whole number.")

        elif choice == "0":
            print("See you next session!")
            break

        else:
            print("Invalid choice, please try again.")
