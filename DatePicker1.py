import time
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
login_url = "https://www.globalsqa.com/demo-site/datepicker/#google_vignette"
driver.get(login_url)
driver.find_element(By.XPATH,"//a [@class = 'close_img']").click()
frame1= driver.find_element(By.XPATH,"//*[@id='post-2661']/div[2]/div/div/div[1]/p/iframe")
driver.switch_to.frame(frame1)
time.sleep(5)
driver.find_element(By.ID,"datepicker").click()

current_date = datetime.now()
next_date = current_date + timedelta(days=0) #aama day = +1 means je current date hoy anei pachi ni date aavi jay jetla  day= +or-digit enter kariye aetle date aavi jay cureent date pachi ni or pehla ni

formated_date = next_date.strftime("%m/%d/%y")

driver.find_element(By.ID,"datepicker").send_keys(formated_date+Keys.TAB) # Keyboard  use karvu hoy to Keys import karvanu
time.sleep(5)
