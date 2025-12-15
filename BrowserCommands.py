from selenium import webdriver
from selenium.webdriver.common.by import By
import time
driver = webdriver.Chrome()
driver.maximize_window()
url = "https://opensource-demo.orangehrmlive.com/"
driver.get(url)
time.sleep(6)

# normalize-space()='Forgot your password?'✔cleans spaces

# driver.find_element(By.XPATH,"//p[normalize-space()='Forgot your password?']").click()
# or
driver.find_element(By.CSS_SELECTOR, "p.oxd-text.oxd-text--p.orangehrm-login-forgot-header").click()
time.sleep(2)
driver.back()
time.sleep(2)
driver.forward()
time.sleep(2)
driver.refresh()
driver.close()

