from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.maximize_window()
url = "https://www.saucedemo.com/"
driver.get(url)

driver.find_element(By.XPATH,"//input[@class = 'input_error form_input']").send_keys("standard_user")
driver.find_element(By.XPATH,"//input[@placeholder = 'Password']").send_keys("secret_sauce")
login = driver.find_element(By.CSS_SELECTOR,"input[type='submit']")

# assert not  login.get_attribute("disabled") #aa line je login text che ae enable che ke ani ae chek kare
#or
assert login.is_enabled()

login.click()

Text=(driver.find_element(By.XPATH,"//span[@class= 'title']").text)
assert "Products" in Text

print(Text)