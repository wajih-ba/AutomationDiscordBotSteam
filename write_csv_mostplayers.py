import requests 

from seleniumbase import SB
import bs4
import csv
class ScrapeSteamDB:
    def __init__(self):
        pass

    def write_csv_from_steamdb(self):
        url = "https://steamdb.info/charts/"
        with SB(headless=True , uc=True) as sb:
            sb.activate_cdp_mode(url)
            elem = sb.get_page_source()
            soup = bs4.BeautifulSoup(elem, "html.parser")
            all_games_state = soup.select_one("#table-apps > tbody")
        games  = all_games_state.find_all("tr")
        with open("steamdb.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["name", "player"])
            for game in games:
                name = game.find_all("td")[2].get_text()
                players = game.find_all("td")[3].get_text()
                writer.writerow([name, players])
        print("CSV file created successfully.")