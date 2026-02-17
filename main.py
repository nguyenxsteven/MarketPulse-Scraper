from scraper.engine import get_tcg_price
from database_handler import init_db, save_price
import time

def run_continuously():
    #initalize tables
    init_db()

    card_name = "Hitmonchan"
    card_url = "https://www.tcgplayer.com/product/167079/pokemon-best-of-promos-rockets-hitmonchan-9-winner?Language=English&page=1"

    print("Market Pulse Active, searching for card price, press CTRL + C to stop")

    while True:
        price = get_tcg_price(card_url)
        if price:
            save_price(card_name, card_url, price)
            print("Waiting 1 minute for next price check...")

        #Waits for 1 minute or 60 seconds
        time.sleep(60)

if __name__ == "__main__":
    run_continuously()