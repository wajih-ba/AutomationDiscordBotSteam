# AutomationDiscordBotSteam

Discord bot that scrapes SteamDB data and shows it in Discord with interactive buttons:
- Top 5 by current players
- Top 5 by sales

The bot sends a message with buttons, then returns results as private (ephemeral) embeds.

## Features

- `steam` or `!steam` command posts a SteamDB panel
- `View Top 5 Games` button:
  - Scrapes https://steamdb.info/charts/
  - Writes to `steamdb.csv`
  - Shows top 5 by player count
- `View Top 5 Sales` button:
  - Scrapes https://steamdb.info/sales/
  - Writes to `steamdbsales.csv`
  - Shows top 5 sales entries
- Command message auto-delete (if bot has permission)
- Buttons are temporarily disabled while scraping to prevent repeated clicks

## Requirements

- Python 3.10+
- Google Chrome installed (used by SeleniumBase)
- A Discord bot token

## Install

```bash
pip install discord.py python-dotenv seleniumbase beautifulsoup4 requests
```

## Environment Setup

Create a `.env` file in the project root:

```env
token=YOUR_DISCORD_BOT_TOKEN
```

Important:
- Keep `.env` private and never commit it.
- Bot should have these permissions in your server/channel:
  - Send Messages
  - Embed Links
  - Read Message History
  - Manage Messages (required to delete command messages)

## Run

```bash
python discord_bot.py
```

Then type in Discord:

```text
steam
```

or

```text
!steam
```

## Project Structure

- `discord_bot.py`: Discord bot, button view, embeds, command handling
- `write_csv_mostplayers.py`: Scraper for Steam charts (players)
- `write_csv_mostsales.py`: Scraper for Steam sales table
- `steamdb.csv`: Output data for player chart scraper
- `steamdbsales.csv`: Output data for sales scraper

## Notes

- Scraping uses SeleniumBase and can take a few seconds.
- The sales scraper currently runs with visible browser mode (`headless=False`) in `write_csv_mostsales.py`.
- If SteamDB changes table structure/selectors, scraper updates may be needed.
