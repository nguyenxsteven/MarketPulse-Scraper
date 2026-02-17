from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
#new imports
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def get_driver():
    #sets up chrome options for a clean run
    chrome_options = Options()

    #runs chrome in background so there is no window popup
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    #identifies bot as regular browser to bypass any blocks
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36 ")

    #finds and installs the right driver for chrome version automatically
    service = Service(ChromeDriverManager().install())
    #initialize actual browser object
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def get_tcg_price(url):
    driver = get_driver()
    try:
        driver.get(url)
        #Wait 10 seconds for price to show up
        wait = WebDriverWait(driver, 10)

        #Matches TCG's current market price display
        price_element = wait.until(
            EC.presence_of_element_located((By.CLASS_NAME, "price-points__upper__price"))
        )

        raw_price = price_element.text #Gets money value

        #cleans data, removes $ and , so it can turn into a decimal
        clean_price = float(raw_price.replace('$', '').replace(',', ''))

        return clean_price
    except Exception as e:
        print(f"Scraping error: {e}")
        return None
    finally:
        driver.quit()






