import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://practice.expandtesting.com/checkboxes")

driver.execute_script("window.scroll(0,document.body.scrollHeight);")  #aa scroll karva mate
time.sleep(2)
driver.find_element(By.XPATH,"//label [@class = 'form-check-label']").click()
# driver.find_element(By.CSS_SELECTOR,"label [class = 'form-check-label']")
time.sleep(2)

driver.find_element(By.XPATH,"//input [@class = 'form-check-input']").click()
# driver.find_element(By.CSS_SELECTOR, "input.form-check-input").click()
#
#
checkboxes =driver.find_elements(By.XPATH,"//label [@class = 'form-check-label']")
#
checked_count=0
for checkbox in checkboxes:
    if checkbox.is_selected():
        checked_count += 1

expected_checked_count = 0

if checked_count == expected_checked_count:
     print("checkbox count verified ")
else :
        print("checkbox count mismatched")

# find all checkboxes
checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")

# count how many are selected
checked_count = 0
for checkbox in checkboxes:
    if checkbox.is_selected():
        checked_count += 1

print("Total checkboxes:", len(checkboxes))
print("Selected checkboxes:", checked_count)
