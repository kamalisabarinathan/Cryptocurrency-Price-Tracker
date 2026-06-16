from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

driver.get("https://coinmarketcap.com/")
time.sleep(5)

coins = driver.find_elements(By.CSS_SELECTOR, "tbody tr")[:10]

data = []

for coin in coins:
    try:
        cols = coin.find_elements(By.TAG_NAME, "td")

        name = cols[2].text
        price = cols[3].text
        change = cols[4].text
        market_cap = cols[7].text

        data.append([name, price, change, market_cap])

    except:
        pass

driver.quit()

df = pd.DataFrame(
    data,
    columns=["Name", "Price", "24h Change", "Market Cap"]
)

df.to_csv("crypto_data.csv", index=False)

print("Data Saved Successfully")