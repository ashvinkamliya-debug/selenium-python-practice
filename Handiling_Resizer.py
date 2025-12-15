import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
browser.maximize_window()
login_url = "https://demo.automationtesting.in/Resizable.html"
browser.get(login_url)

resizable_element = browser.find_element(By.XPATH,"//div [@class ='ui-resizable-handle ui-resizable-se ui-icon ui-icon-gripsmall-diagonal-se']")
initial_element_size = browser.find_element(By.ID,"resizable")

initial_size = initial_element_size.size #.size thi aapdne size male web element nu
print("initial_size :",initial_size)
time.sleep(5)
action_chains = ActionChains(browser)
action_chains.click_and_hold(resizable_element).move_by_offset(250,250).release().perform()
time.sleep(5)

resize_element = initial_element_size.size
print("Resize element",resize_element)
time.sleep(5)
browser.quit()