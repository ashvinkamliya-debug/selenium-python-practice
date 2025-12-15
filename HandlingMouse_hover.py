import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.maximize_window()
login_url = "https://demo.automationtesting.in/Datepicker.html"
driver.get(login_url)
actions = ActionChains(driver) # mouse hover karva mate action chain use thay

hover_element = driver.find_element(By.XPATH,"//a[@href = 'SwitchTo.html']")
time.sleep(2)
actions.move_to_element(hover_element).perform() #(perform use thay hover kare ae)

driver.find_element(By.XPATH,"//a[@href = 'Frames.html']").click()
time.sleep(2)
