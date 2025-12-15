import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Firefox()
driver.maximize_window()
login_url = "https://the-internet.herokuapp.com/"

driver.get(login_url)
driver.find_element(By.LINK_TEXT,'Broken Images').click()

images = driver.find_elements(By.TAG_NAME,"img")

print(f"Print total imaged : {len(images)}")

for image in images:
    src = image.get_attribute('src')
    response = requests.get(src)
    if response.status_code != 200:
        print(f"Broken img :{src}(status code {response.status_code})")