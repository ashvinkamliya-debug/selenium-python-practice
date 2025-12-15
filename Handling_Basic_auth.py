import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
username = "admin"
password = "admin"

driver = webdriver.Chrome()
driver.maximize_window()
login_url = "https://admin:admin@the-internet.herokuapp.com/basic_auth"
driver.get(login_url)
time.sleep(4)
#https://username:password@domain/path  where domain/path =  the-internet.herokuapp.com/basic_auth) and uper usernam and passowrd banne ma admin che so admin: admin
#aama jayre basic auth hoy and insepct na kari sahkiye tyare fix hoy aavi rit nu formate




#ooc ctr+shif+n = incagnito mode