from curl_cffi import requests
from parsel import Selector
import mysql.connector
import gzip
import os
import re


cookies = {
    'username': '',
    'cart': '',
    'cart_freeze': 'false',
    'quote': '',
    'session_id': '8b419a711f457e26ccab354d708f87e6',
    'clock_skew_ms': '-2083',
    '_gid': 'GA1.2.927619130.1781782991',
    '_ga_2W2T3M6RN3': 'GS2.2.s1781782990$o1$g0$t1781782990$j60$l0$h0',
    '_ga': 'GA1.1.11933542.1781781674',
    '_session': 'ckNVNVV2NER4S1k1TDAranBnOVRNdUZMdUNTOVBVeU5naHl0OWFNc1Z4OFB3RjBEVDQwcCtRZkxjTk5jdzU2RHg2K0I0R3JFbE1TUnlBcTIxNVdoMlE9PS0tK3pVQlZqZE5lYWI1aFg1eXBSaGMvdz09--192914b2b35d15c693db88a83e052ad2cba48e94',
    '_ga_G4ENPJ5RV1': 'GS2.1.s1781781674$o1$g1$t1781783180$j59$l0$h0',
}


headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'en-US,en;q=0.9',
    'Connection': 'keep-alive',
    'If-None-Match': 'W/"17b617735e8493869b034fce2b609d31"',
    'Referer': 'https://www.pololu.com/product/749',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}


base_url = "https://www.pololu.com/product/"
save_folder = r"D:\pagesave\pololu"


def write_html_direct_gzip(data, file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with gzip.open(file_path, "wb") as f:
        f.write(data)

    return file_path


def url_to_filename(url):
    clean = re.sub(r"[^a-zA-Z0-9]", "_", url)
    return f"{clean}.html.gz"


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="pololu_db"
    )


def create_product_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS category_products (
            id INT AUTO_INCREMENT PRIMARY KEY,
            category_url TEXT,
            product_url TEXT,
            status INT DEFAULT 0,
            UNIQUE KEY unique_product (category_url(255), product_url(255))
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()

def get_category_urls():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT url FROM category_urls WHERE status = 0")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return [i[0] for i in data]


def update_status(category_url):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE category_urls SET status = 1 WHERE url = %s",
        (category_url,)
    )

    conn.commit()
    cursor.close()
    conn.close()


def insert_products(rows):
    if not rows:
        return

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
        INSERT INTO category_products (category_url, product_url, status)
        VALUES (%s, %s, %s)
    """

    cursor.executemany(sql, rows)

    conn.commit()
    cursor.close()
    conn.close()


def scrape_category(category_url):

    response = requests.get(
        category_url,
        cookies=cookies,
        headers=headers
    )

    if response.status_code != 200:
        return []

    filename = url_to_filename(category_url)
    file_path = os.path.join(save_folder, filename)

    if os.path.exists(file_path):
        print("Skipped (already saved):", file_path)
    else:
        write_html_direct_gzip(
            response.text.encode("utf-8"),
            file_path
        )
        print("Saved:", file_path)

    html_data = Selector(response.text)

    product_ids = html_data.xpath(
        "//div[contains(@class,'order_form_container')]//div//@data-product-id"
    ).getall()

    product_ids = list(set(product_ids))

    full_urls = [f"{base_url}{pid}" for pid in product_ids]

    return [(category_url, p, 0) for p in full_urls]


if __name__ == "__main__":

    create_product_table()
    category_urls = get_category_urls()

    print("Pending categories:", len(category_urls))

    for cat_url in category_urls:
        print("Scraping:", cat_url)

        rows = scrape_category(cat_url)

        insert_products(rows)

        update_status(cat_url)

    print("DONE ✔ All data processed with resume system")


