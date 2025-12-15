from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.maximize_window()
login_url = "https://the-internet.herokuapp.com/"
driver.get(login_url)

driver.find_element(By.LINK_TEXT,"Frames").click()
driver.find_element(By.LINK_TEXT,"Nested Frames").click()

#Switching to  Tope Frame

driver.switch_to.frame('frame-top')

# Switching to  Middle Frame

driver.switch_to.frame('frame-middle')
content = driver.find_element(By.ID,"content").text
print("Content in middle frame",content)

# Switch to default Content

driver.switch_to.default_content()

#Switch to Bottom Frame

driver.switch_to.frame('frame-bottom')
# content_bottom = driver.find_element(By.XPATH,"/html/body").text
#or tag name thi pan karu shakiye
content_bottom = driver.find_element(By.TAG_NAME,"body").text

print("Content in Bottom  frame",content_bottom)