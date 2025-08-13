# Python script to convert TUTO Hockey calendar to Google Calendar CSV format

1. Copy-paste the data from https://www.tutohockey.fi/ottelut/ into `tuto-games-raw.txt`
2. One of the games had a different `-` between team names than others, fix manually
3. Set `INCLUDE_AWAY_GAMES` to True if you want all games. Defaults to only home games.
4. Run `python games-from-txt-to-csv.py`
5. Import `tuto-calendar-2025-26.csv` to Google Calendar
