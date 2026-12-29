# Match / Rank Tracker

A simple Python CLI tool to keep track of my competitive gaming matches, ranks, and winrates in a local SQLite database.

## Features
- View all games and their current rank
- Add a new game
- Update the rank of an existing game
- Log a match (date, Win/Loss/Draw, score/KDA, optional note)
- View match history and winrate per game
- Delete a game and its linked matches
- Export all matches to a CSV file (`exports/matches_report.csv`)

## Project Structure
- `domain/` – `Game` and `Match` dataclasses
- `data_layer/` – SQLite setup (`database.py`) and repositories (`game_repository.py`, `match_repository.py`)
- `service_layer/` – Logic for winrate and CSV export (`tracker_service.py`)
- `ui_layer/` – Terminal menu (`cli.py`)
- `data/` – Folder for the local SQLite database (`match_tracker.db`)
- `exports/` – Folder where CSV reports are saved (ignored by Git)
- `main.py` – Entry point

## Database
Uses SQLite with two tables (`FOREIGN KEY` with `ON DELETE CASCADE`):
- `games`: `id`, `name`, `genre`, `current_rank`
- `matches`: `id`, `game_id`, `date`, `result`, `score`, `note`

## Setup & Usage
1. Clone the repo and go into the folder:
   ```bash
   git clone https://github.com/MathiasV917/Eindevaluatie-python.git
   cd Eindevaluatie-python
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\Activate.ps1
   # Mac/Linux: source .venv/bin/activate
   ```
3. Run `pip install -r requirements.txt` (only standard library modules are used, so no extra packages are needed).
4. Copy `settings.example.py` to `settings.py` in the root folder. It should contain:
   ```python
   DB_PATH = "data/match_tracker.db"
   EXPORT_DIR = "exports"
   ```
5. Put the sample database `match_tracker.db` inside the `data/` folder. If you skip this, the app creates a new empty database automatically on first run.
6. Start the app:
   ```bash
   python main.py
   ```