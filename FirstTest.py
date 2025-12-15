from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Firefox()
driver.get("https://www.selenium.dev/")
driver.maximize_window()

# Inspact  kari ne head ma jai ne selenium title par javanu (https://www.selenium.dev/) tya tile hashe ad aa page me tile selenium che

title = driver.title
print(title)

# kai pan verify karvu hoy to assert no uase thay
assert "Selenium" in title
driver.quit()

