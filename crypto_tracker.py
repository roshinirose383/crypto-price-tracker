from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://coinmarketcap.com/")

time.sleep(5)

coins = []
prices = []

rows = driver.find_elements(By.XPATH, "//table/tbody/tr")[:10]

for row in rows:
    try:
        coin = row.find_element(By.XPATH, ".//td[3]").text
        price = row.find_element(By.XPATH, ".//td[4]").text

        coins.append(coin)
        prices.append(price)

    except:
        pass



df = pd.DataFrame({
    "Coin": coins,
    "Price": prices
})

df.to_csv("crypto_data.csv", index=False)

print(df)
print("Data Saved Successfully!")
input("Press Enter to close browser...")