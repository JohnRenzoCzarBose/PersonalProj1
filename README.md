# PersonalProj1
# Game Backlog Tracker

A simple command-line application built with Python that allows users to manage and track their video game backlog.

## Features

- **Add Game** – Add a game with its title, platform, genre, and status.
- **View All Games** – Display all games stored in the tracker.
- **Update Game** – Modify the details of an existing game.
- **Remove Game** – Remove a game with a deletion confirmation.
- **Game Status Management** – Categorize games using the following statuses:
  - Backlog
  - Playing
  - Completed
  - Dropped
- **Data Persistence** – Store game records in a JSON file.

## Technologies Used

- Python
- JSON

## Project Structure

```text
Game-Backlog-Tracker/
│
├── data/
│   └── games.json
│
├── main.py
├── .gitignore
└── README.md
```

## Requirements

- Python 3 installed on your computer.

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Run the application:

```bash
python3 main.py
```

## Data Storage

Game records are stored in `data/games.json`.


## Purpose

This project was developed as a Python programming practice project to improve my understanding of:

- Python functions and control flow
- Lists and dictionaries
- File handling
- JSON data serialization and deserialization
- Input validation and error handling
- CRUD operations (Create, Read, Update, Delete)
