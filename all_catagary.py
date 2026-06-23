# from curl_cffi import requests
# from parsel import Selector

# base_url = "https://www.pololu.com"

# headers = {
#     'Upgrade-Insecure-Requests': '1',
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
#     'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"Windows"',
# }

# response = requests.get('https://www.pololu.com/', headers=headers)

# if response.status_code == 200:
#     html_data = Selector(response.text)
    
#     url = html_data.xpath("//div[contains(@class,'menu')]//ul//li//a[contains(@href,'/category/')]/@href").getall()

#     url = url[:-3]  # remove last 3 items
#     full_urls = [f"{base_url}{u}" for u in url]
#     print(full_urls)



from curl_cffi import requests
from parsel import Selector
import mysql.connector

base_url = "https://www.pololu.com"

headers = {
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}


# DB CONNECTION
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="pololu_db"
    )


# CREATE TABLE
def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS category_urls (
            id INT AUTO_INCREMENT PRIMARY KEY,
            url TEXT,
            status INT DEFAULT 0
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()


# INSERT DATA
def insert_data(url_list):
    conn = get_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO category_urls (url, status) VALUES (%s, %s)"

    values = [(u, 0) for u in url_list]

    cursor.executemany(sql, values)

    conn.commit()
    cursor.close()
    conn.close()


# SCRAPER (NO CHANGE)
response = requests.get('https://www.pololu.com/', headers=headers)

if response.status_code == 200:
    html_data = Selector(response.text)

    url = html_data.xpath(
        "//div[contains(@class,'menu')]//ul//li//a[contains(@href,'/category/')]/@href"
    ).getall()

    url = url[:-3]  # remove last 3 items

    full_urls = [f"{base_url}{u}" for u in url]

    print(full_urls)

    create_table()
    insert_data(full_urls)