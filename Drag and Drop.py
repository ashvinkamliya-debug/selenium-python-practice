

import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.maximize_window()
login_url = "https://the-internet.herokuapp.com/drag_and_drop"
driver.get(login_url)

Source_element = driver.find_element(By.ID,"column-a") #table a che aa
destination_element = driver.find_element(By.ID,"column-b")# table b che aa

actions = ActionChains(driver) #hamesha yad rakho actions nai ActionChains aavshe
actions.drag_and_drop(Source_element,destination_element).perform() #perfomr() khass yad rakhvanu
time.sleep(5)
driver.quit()

#5.09