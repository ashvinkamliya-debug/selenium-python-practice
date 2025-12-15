from selenium import webdriver
from selenium.webdriver.common.by import By

driver= webdriver.Firefox()
driver.maximize_window()
login_url = "https://www.selenium.dev/"

driver.get(login_url)
driver.switch_to.new_window()
driver.get("https://playwright.dev/")
number_of_tabs = len(driver.window_handles)
print(number_of_tabs)
tabs_value = driver.window_handles
print(tabs_value)
current_tab = driver.current_window_handle
print(current_tab)
# driver.find_element(By.XPATH,'//a[@class = "getStarted_Sjon"]').click()
driver.find_element(By.CSS_SELECTOR,'a[class = "getStarted_Sjon"]').click()
FirstTab = driver.window_handles[0]
if current_tab != FirstTab:
    driver.switch_to.window(FirstTab)
driver.find_element(By.LINK_TEXT,"Downloads").click()

# 3.05

