import requests 
from seleniumbase import SB
import bs4
import csv
import time 
class ScrapeSteamDB:
    def __init__(self):
        pass

    def write_csv_from_steamdb(self):
        url = "https://steamdb.info/sales/"
        with SB(headless=True , uc=True) as sb:
            sb.activate_cdp_mode(url)
            sb.click('#DataTables_Table_0 > thead > tr > th.dt-type-numeric.dt-orderable-asc.dt-orderable-desc.dt-ordering-desc > div > span.dt-column-title > span')
            elem = sb.get_page_source()
            soup = bs4.BeautifulSoup(elem, "html.parser")
            all_games_state = soup.select_one("#DataTables_Table_0 > tbody")
        games  = all_games_state.find_all("tr")
        with open("steamdbsales.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Name", "Sales"])
            for game in games:
                name = game.find_all("td")[2].find("a").get_text().strip()
                sales = game.find_all("td")[3].get_text().strip()
                writer.writerow([name, sales])
        print("CSV file created successfully.")
