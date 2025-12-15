import time

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.maximize_window()
login_url = "https://the-internet.herokuapp.com/"
driver.get(login_url)

driver.find_element(By.LINK_TEXT,"Frames").click()
driver.find_element(By.LINK_TEXT,"iFrame").click()
driver.find_element(By.CSS_SELECTOR,'div.tox-icon > svg:nth-child(1)').click()

# sos iframe ni Id hase inspect kari ne joiae tya lakhelu hoy i fame id
iFrame = driver.find_element(By.ID,'mce_0_ifr')
driver.switch_to.frame(iFrame) #imp in iframe switcg to

Text_editor = driver.find_element(By.ID,"tinymce")
time.sleep(5)
# Text_editor.clear()  #script ahiya thi fail thay che kem ke TinyMCE editor che ae read only mode che else script sachi che
# Text_editor.send_keys("This is Selenium with Python IFrame Tutorial")
# time.sleep(5)

driver.switch_to.default_content()  # default contenct aetle main page hoy aema aavi javay
selenium_link = driver.find_element(By.LINK_TEXT,'Elemental Selenium')
selenium_link.click()