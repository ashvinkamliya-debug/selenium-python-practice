from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()
url= "https://rahulshettyacademy.com/angularpractice/"
driver.get(url)

# driver.find_element(By.NAME,"name").send_keys("Ash")
 # if css path thi jovu hoy to
# driver.find_element(By.CSS_SELECTOR,"input[name = 'name']").send_keys("ash")
# same x path ma khali // adn @ no j farak #badha cases ma aavi rite x path mathi css nai aave
driver.find_element(By.XPATH,"//input[@name='name']").send_keys("ash")



driver.find_element(By.NAME,"email").send_keys("ash@gmail.com")
driver.find_element(By.ID,"exampleInputPassword1").send_keys("pass123")
driver.find_element(By.ID,"exampleCheck1").click()
# // if want to creat x path any element then
#   tagname[@attribute='value']  (tage name aetle starting ma je hoy < kari ne ae)(niche je che ae submit valu exp che
#    Xpath =//tagname[@attribute='value'] //input[@type='submit']
#  CSS = tagname[attribute='value'] //input[@type='submit']
driver.find_element(By.XPATH,"//input[@type='submit']").click()
# je success msg aave ane print karva mate

# success = driver.find_element(By.XPATH,"//div[@class='alert alert-success alert-dismissible']").text

# also class name thi pan thay  and aleart pachi Space  che aeno meaningaema total 3 name che class na koi bhi aek lai sahkiye )
success = driver.find_element(By.CLASS_NAME,"alert").text

print(success)

assert "Success"in success