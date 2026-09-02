import os
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
import re
import time
import csv
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
import requests

opt = Options()
opt.add_argument('--disable-blink-features=AutomationControlled')
web = Chrome(options=opt)

headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.6261.95 Safari/537.36',
    'Referer':'https://www.xiaohongshu.com/explore'
}

def sanitize_filename(filename):
    obj = re.compile(r'[<>:"/\\|?*]')
    filename2 = obj.sub('_', filename)
    filename2 = filename2.strip()
    return filename2

def login():
    telephone = input("请输入手机号：").strip()
    cookie = input("请输入 Cookie（下载视频需要，可从浏览器开发者工具复制）：").strip()
    if cookie:
        headers['Cookie'] = cookie

    web.get("https://www.xiaohongshu.com/explore?channel_id=homefeed_recommend")
    time.sleep(3)
    web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div/div[1]/div[3]/div[2]/form/label[1]/input").send_keys(telephone)
    web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div/div[1]/div[3]/div[2]/form/label[2]/span").click()
    number = input("验证码(可能需要等待几秒钟)：")
    web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div/div[1]/div[3]/div[2]/form/label[2]/input").send_keys(number)
    web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div/div[1]/div[3]/div[3]/span/div").click()
    web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div/div[1]/div[3]/div[2]/form/button").click()
    time.sleep(5)

def start():
    web.get("https://www.xiaohongshu.com/explore?channel_id=homefeed_recommend")
    time.sleep(3)
    web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div/div[1]/div[1]").click()
    time.sleep(1)

""" def getVedio(url,name):
    response1 = requests.get(url,headers=headers)
    code = response1.content.decode()
    obj = re.compile(r'<meta name="og:video" content="(?P<vediourl>.*?)">',re.S)
    result = obj.finditer(code)
    for i in result:
        vediourl = i.group("vediourl")
    response2 = requests.get(vediourl, stream=True)
    try:
        with open(f"./文章存放处/{name}/vedio.mp4","wb") as f:
            for chunk in response2.iter_content(chunk_size=8192):
                f.write(chunk)
    except NoSuchElementException:
        pass
    except os.error as e:
        pass """

def getEssay(url,name):
    web.get(url)
    time.sleep(3)
    #web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div/div[1]/div[1]").click()
    #time.sleep(1)

    """ try:
        img = web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div[2]/div[2]/div/div[1]/div[2]/div/div/div[2]/div/div[2]/div/img")
        img_data = img.screenshot_as_png
        with open(f"./文章存放处/{name}/picture.png","wb") as file:
            file.write(img_data)
    except NoSuchElementException:
        getVedio(url,name)
    except NoSuchElementException:
        pass """

    """ try:
        title = web.find_element(By.ID,"detail-title")
        title_data = title.text
        with open(f'./文章存放处/{name}/title.txt', mode="w", encoding='utf-8') as f1:
            f1.write(title_data)
    except NoSuchElementException:
        pass """

    try:
        content_tag = web.find_element(By.ID,"detail-desc").get_attribute("outerHTML")
        """ obj1 = re.compile(r'<span class="note-text" data-v-610be4fa="">.*?<span>(?P<content>.*?)</span>',re.S)
        result1 = obj1.finditer(content_tag)
        for j in result1:
            content_data = j.group("content")
            with open(f'./文章存放处/{name}/content.txt', mode="w", encoding='utf-8') as f2:
                f2.write(content_data) """
        obj2 = re.compile(r'<a id="hash-tag" target="_blank" class="tag" href=".*?" data-v-39010cd1="">(?P<tag>.*?)</a>',re.S)
        result2 = obj2.finditer(content_tag)
        f = open('./文章存放处/tag.csv',mode='a',encoding='utf-8',newline='')
        for j in result2:
            tag_data = j.group("tag")
            csvwriter = csv.writer(f)
            csvwriter.writerow([tag_data[1:]])
        f.close()
    except NoSuchElementException:
        pass

    web.back()

def getAllEssay():
    os.makedirs("./文章存放处", exist_ok=True)
    el1 = web.find_element(By.XPATH,"/html/body/div[2]/div[1]/div[2]/div[2]/div")
    k = 0
    """ i = 0
    while(i < 7):
        current_scroll_top = web.execute_script("return arguments[0].scrollTop;", el1)
        web.execute_script("arguments[0].scrollTop = arguments[1];", el1, current_scroll_top + 1000)
        time.sleep(0.5)
        i += 1
    time.sleep(1) """
    el2 = web.find_elements(By.CLASS_NAME,"note-item")

    obj = re.compile(r'<a data-v-a264b01a="" class="cover mask ld" target="_self" href="(?P<essay_url>.*?)".*?><img data-v-a264b01a="" src="(?P<img_url>.*?)" fetchpriority="auto" loading="lazy" decoding="async" data-xhs-img="" elementtiming="card-exposed" style=".*?">.*?<div data-v-a264b01a="" class="footer"><a data-v-a264b01a="" target="_self" class="title">.*?<span data-v-51ec0135="" data-v-a264b01a="">(?P<essay_title>.*?)</span>',re.S)
    for i in el2:
        web.execute_script("arguments[0].scrollIntoView(true);", i)
        el2Content = i.get_attribute("outerHTML")
        result = obj.finditer(el2Content)
        for j in result:
            k += 1
            print(j.group("essay_url"))
            print(j.group("img_url"))
            essay_title = j.group("essay_title")
            print("\n")

            essay_url = "https://www.xiaohongshu.com" + j.group("essay_url")
            essay_title = sanitize_filename(essay_title)
            getEssay(essay_url,essay_title)
    web.refresh()
