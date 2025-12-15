import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
login_url = "https://the-internet.herokuapp.com/"
driver.get(login_url)

driver.find_element(By.LINK_TEXT,"JavaScript Alerts").click()

Aleart_Button =driver.find_element(By.XPATH,"//button[@onclick = 'jsAlert()']")

Aleart_Button.click()

aleart = driver.switch_to.alert #aleart ma aapde inspect ke kai na kari shakiye aetle locator na male so aapde switch to aleart use kariye tena mate
aleart_text = aleart.text
print(aleart_text)
time.sleep(3)
aleart.accept() #aantathi aleart close thai jay
time.sleep(3)

# have uper hatu ae accept mate niche have cancel mate ni script
Aleart_Button =driver.find_element(By.XPATH,"//button[@onclick = 'jsConfirm()']")

Aleart_Button.click()

aleart = driver.switch_to.alert #aleart ma aapde inspect ke kai na kari shakiye aetle locator na male so aapde witch to aleart use kariye tena mate
aleart_text = aleart.text
print(aleart_text)
time.sleep(3)
aleart.dismiss() #aantathi aleart Dismiss  thai jay
time.sleep(3)

#niche valu input mate

Aleart_Button =driver.find_element(By.XPATH,"//button[@onclick = 'jsPrompt()']")

Aleart_Button.click()

aleart = driver.switch_to.alert #aleart ma aapde inspect ke kai na kari shakiye aetle locator na male so aapde witch to aleart use kariye tena mate
aleart_text = aleart.text
print(aleart_text)
time.sleep(3)
aleart.send_keys("This is selenium with python tutorial ")
aleart.accept() #aantathi aleart Dismiss  thai jay
time.sleep(3)

#4.04