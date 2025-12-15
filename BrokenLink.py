# https: // jqueryui.com /
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Firefox()
driver.maximize_window()
login_url = "https://jqueryui.com/"

driver.get(login_url)

all_links=driver.find_elements(By.TAG_NAME,"a") #aakhi website ni badhi link aavi jay kem ke tag a ma che badhi link

print(f"Total Number of links  on the page:{len(all_links)}")

for link in all_links :
    href = link.get_attribute('href')
    response = requests.get(href)
    if  response.status_code>=400:
        print(f"Broken Link :{href}(status code : {response.status_code})")

driver.quit()