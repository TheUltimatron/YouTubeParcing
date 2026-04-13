import selenium
from selenium import webdriver

driver = webdriver.Chrome()

xpath = '//ytd-app/div[@id="content"]//ytd-browse[@role="main"]//div[@id="primary"]/ytd-rich-grid-renderer/div[@id="contents"]/ytd-rich-item-renderer[1]//h3/a[@id="video-title"]'
driver.get('https://www.youtube.com/channel/UCZUrS0zDszsXI_5ir_tI3cg/videos')
video_title = driver.find_element_by_xpath(xpath).text
print(video_title)