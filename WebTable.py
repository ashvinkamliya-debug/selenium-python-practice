# https://cosmocode.io/automation-practice-webtable/

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Firefox()
driver.maximize_window()
driver.get("https://cosmocode.io/automation-practice-webtable/")
driver.execute_script("window.scrollTo(0,700)") #scroll karva mate and 0 thi 700 ae value che

table = driver.find_element(By.ID,"countries")
rows = table.find_elements(By.TAG_NAME,"tr")
row_count = len(rows)
print(row_count)

target_value = "Andorra"
found = False #start ma haju value mali hoto nathi aetle false set karvama aave che

for row in rows :
    cells = row.find_elements(By.TAG_NAME,"td")
    for cell in cells :
        if target_value in cell.text:
            print(f"Found value'{target_value}'") # 2 var loop che beacouse pela row mate and pachi row ma je column che aeni mate for loop che
            found = True
            break
        if found :
            break
if not found :
    print(f"target value '{target_value}'not found")