from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver= webdriver.Firefox()
driver.maximize_window()
login_url = "https://the-internet.herokuapp.com/"

driver.get(login_url)

driver.find_element(By.LINK_TEXT,'Dropdown').click()
#or
# driver.find_element(By.CSS_SELECTOR, "a[href='/dropdown']").click() #cssselector


dropdown_element=driver.find_element(By.ID,"dropdown")
select = Select(dropdown_element)



# select value by visible text
# selecte the value by Index
# Select the option by using a value

# select.select_by_visible_text("Option 2") #Select value by visible text
# select.select_by_index(2)   #index value count 0 this sharu thay
# select.select_by_value('2') #inspect ma jau ne joi levani value

# option_count = len(select.options)
#
# expected_count = 3
#
# if option_count == expected_count:
#     print("Test case passed count is correct ")
# else :
#     print("Test case faild count is incorrect ")


target_value ="Option 2"

for option in select.options:
    if option.text == target_value:
        option.click()
        print(f"selected Option is {target_value}")
        break
    else:
        print(f"Options'{target_value}'not found")


    # how to interect with dropdown
    # how to use select class
    # how to use 3 diffrent methods
    # select by valu index and viible text
    # how to count dropdown value
    #loop the desisred  dropdown value and if the desired  value found  select the value

