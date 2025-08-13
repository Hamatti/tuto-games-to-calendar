"""
Convert copy-pasted program from https://www.tutohockey.fi/ottelut/ into
a Google Calendar compatible CSV.

Set INCLUDE_AWAY_GAMES to True if you want all games. Defaults to only home games.
"""

from datetime import datetime
from typing import Self
import csv

INCLUDE_AWAY_GAMES = False


class Game:

    def __init__(self: Self, date: str, time: str, teams: str) -> Self:
        _, date = date.split(" ")
        self.date = datetime.strptime(date, "%d.%m.%Y")
        self.time = time
        home_team, away_team = teams.split("–")
        self.home_team = home_team.strip()
        self.away_team = away_team.strip()

    def __str__(self: Self) -> str:
        return f"{datetime.strftime(self.date, '%Y-%m-%d')} {self.time}: {self.home_team}—{self.away_team}"


games = []

with open("tuto-games-raw.txt", "r") as infile:
    data = infile.readlines()
    games_data = [game.split("\t") for game in data]
    for game_data in games_data:
        try:
            game = Game(*game_data)
            games.append(game)
        except ValueError as e:
            print(e)
            print(game_data)

with open("tuto-calendar-2025-26.csv", "w") as csvfile:
    writer = csv.writer(csvfile)
    headers = ["Subject", "Start date", "Start time", "End time"]
    writer.writerow(headers)

    for game in games:
        if game.home_team != "TUTO Hockey" and not INCLUDE_AWAY_GAMES:
            continue

        start_hour, start_minutes = game.time.split(":")
        end_hour = int(start_hour) + 3

        row = [
            f"{game.home_team} - {game.away_team}",
            f"{datetime.strftime(game.date, '%Y-%m-%d')}",
            f"{game.time}",
            f"{end_hour}:{start_minutes}",
        ]

        writer.writerow(row)
