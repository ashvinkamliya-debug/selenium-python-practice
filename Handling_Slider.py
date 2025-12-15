import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By


browser = webdriver.Chrome()
browser.maximize_window()
login_url = "https://the-internet.herokuapp.com/horizontal_slider"
browser.get(login_url)

slider = browser.find_element(By.XPATH,"//input[@type ='range']")
actions = ActionChains(browser)
actions.click_and_hold(slider).move_by_offset(5,0).release().perform()#aama pela aapde click and hold karyu pachi x axis and y axis ni value aapi and llast ma hold remove kariye aetle relase use karyu and action chian sathe last ma perfrom to aavshe j toj thashe
time.sleep(6)