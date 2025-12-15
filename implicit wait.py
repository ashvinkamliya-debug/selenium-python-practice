
from selenium import webdriver
from selenium.webdriver.common.by import By



driver=webdriver.Chrome()
driver.implicitly_wait(5) #so implicitu wait means aa je second add kari max aetlu wait kare and jo aena pela elment mali jay to te aagal vadhi jay and for ex 5 sec pachi pan element na male to error throw kare
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.find_element(By.ID,"login-button").click()
driver.find_element(By.ID,"react-burger-menu-btn").click()
driver.find_element(By.ID,"logout_sidebar_link").click()
driver.quit()