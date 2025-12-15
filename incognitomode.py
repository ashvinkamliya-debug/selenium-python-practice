import time

from selenium import webdriver
from selenium.webdriver.firefox.options import Options

# from selenium.webdriver.chrome.options import Options #aa chrome nu option and firefox nu option alag aave ae import karvanu

# chrome_options = Options()
# chrome_options.add_argument("--incognito")  #must Remember  add.argument ma -- incognito
#
# driver= webdriver.Chrome(options=chrome_options) #option = chrome option aama add karishu pachi incaginito ma open thashe
# driver.maximize_window()
# time.sleep(5)
# driver.get("https://search.brave.com/search?q=gppgle")

# firfox mate niche

firefox_options =  Options()
firefox_options.add_argument("--private")  #must remmebe add.argument ma -- incognito

driver = webdriver.Firefox(options=firefox_options) # option = chrome option aama add karishu pachi incaginito ma open thashe
driver.maximize_window()
time.sleep(5)
driver.get("https://search.brave.com/search?q=gppgle")