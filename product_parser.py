# from curl_cffi import requests
# from parsel import Selector
# import json
# from urllib.parse import urljoin

# cookies = {
#     'username': '',
#     'cart': '',
#     'cart_freeze': 'false',
#     'quote': '',
#     'session_id': '8b419a711f457e26ccab354d708f87e6',
#     '_gid': 'GA1.2.927619130.1781782991',
#     '_ga_2W2T3M6RN3': 'GS2.2.s1781782990$o1$g0$t1781782990$j60$l0$h0',
#     '_ga': 'GA1.1.11933542.1781781674',
#     '_session': 'N1k1OUZJMXpoa2hhbHgxUWhoRlMwOWo2b0MySFdwdmNSaXB6ZnBZMVAyVU92MFRWeVRqZ3c1Wjh1WGlJVEN6Q3BLTlFUSGlnNFlGNVR6MXFCV2dJVnc9PS0tRWtoM3plZmFYVk9kbFN2eTlzYkU5UT09--d96f18ae16cbe4cf208d9f6b134240f05f90710c',
#     '_ga_G4ENPJ5RV1': 'GS2.1.s1781786087$o2$g0$t1781786089$j58$l0$h0',
# }

# headers = {
#     'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
#     'Accept-Language': 'en-US,en;q=0.9',
#     'Cache-Control': 'max-age=0',
#     'Connection': 'keep-alive',
#     'If-None-Match': 'W/"c357beb204a509d534dd70dd4ac8fdb9"',
#     'Referer': 'https://www.pololu.com/category/76/3pi-robots-and-accessories',
#     'Sec-Fetch-Dest': 'document',
#     'Sec-Fetch-Mode': 'navigate',
#     'Sec-Fetch-Site': 'same-origin',
#     'Sec-Fetch-User': '?1',
#     'Upgrade-Insecure-Requests': '1',
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
#     'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"Windows"',
#     # 'Cookie': 'username=; cart=; cart_freeze=false; quote=; session_id=8b419a711f457e26ccab354d708f87e6; _gid=GA1.2.927619130.1781782991; _ga_2W2T3M6RN3=GS2.2.s1781782990$o1$g0$t1781782990$j60$l0$h0; _ga=GA1.1.11933542.1781781674; _session=N1k1OUZJMXpoa2hhbHgxUWhoRlMwOWo2b0MySFdwdmNSaXB6ZnBZMVAyVU92MFRWeVRqZ3c1Wjh1WGlJVEN6Q3BLTlFUSGlnNFlGNVR6MXFCV2dJVnc9PS0tRWtoM3plZmFYVk9kbFN2eTlzYkU5UT09--d96f18ae16cbe4cf208d9f6b134240f05f90710c; _ga_G4ENPJ5RV1=GS2.1.s1781786087$o2$g0$t1781786089$j58$l0$h0',
# }

# response = requests.get('https://www.pololu.com/product/3093', cookies=cookies, headers=headers)

# result_dict ={}
# if response.status_code == 200:
#     html_data = Selector(text=response.text)

#     script = html_data.xpath(
#         "//script[contains(text(),'sku')]/text()"
#     ).getall()

#     if script:
#         json_text = script[-1]

#         data = json.loads(json_text)

#         # print(data)

#         result = {
#             "name": data.get("name"),
#             "sku": data.get("sku"),
#             "brand": data.get("brand"),
#             "description": data.get("description"),
#             "image": data.get("image"),
#             "price": data.get("offers", {}).get("price"),
#             "currency": data.get("offers", {}).get("priceCurrency"),
#             "url": data.get("offers", {}).get("URL"),
#             "availability": data.get("offers", {}).get("availability"),
#         }

#         # print(result)

#     specs_list = []

#     specs = html_data.xpath(
#         "//h3[contains(normalize-space(),'Specifications')]/following-sibling::ul[1]/li"
#     )

#     for li in specs:
#         text = " ".join(li.xpath(".//text()").getall()).strip()
#         specs_list.append(text)

#     print(specs_list)

#     # price = html_data.xpath(
#     #     "//table[contains(@class,'pricing')]//th/text()").getall()
#     # print(price)


#     price = html_data.xpath("//table[contains(@class,'pricing')]//td/text()").getall()

#     price = [i.strip() for i in price if i.strip()]

#     price_dict = {}

#     # ensure only full pairs
#     for i in range(0, len(price) - 1, 2):
#         key = price[i]
#         value = price[i + 1]
#         price_dict[key] = value

#     # print(price_dict)

    
        
# url_cheng = ["specs", "resources"]
# lst = []

# for i in url_cheng:
#     cheng_url = f"https://www.pololu.com/product/{str(data.get('sku'))}/{i}"
#     lst.append(cheng_url)

# # Loop through ALL URLs in the list
# for new_data in lst:   
#     response1 = requests.get(new_data, cookies=cookies, headers=headers)

#     if response1.status_code == 200:
#         space_data = Selector(text=response1.text)

#         # Check if the current URL ends with 'specs'
#         if new_data.endswith("specs"):
#             keys = space_data.xpath("//table[contains(@class,'specifications')]//tr//th//text()").getall()
#             values = space_data.xpath("//table[contains(@class,'specifications')]//tr//td//text()").getall()
#             result_dict = {k.strip().rstrip(':'): v.strip() for k, v in zip(keys, values)}
#             # print("Specs Dictionary:", result_dict)

#         # Check if the current URL ends with 'resources'
#         elif new_data.endswith("resources"):
            
#             resource_path = space_data.xpath("//ul[contains(@class,'resources attached_files')]//a//@href").get()

#             if resource_path:
       
#                 base_url = "https://www.pololu.com"
                
        
#                 full_resource_url = urljoin(base_url, resource_path)
                
#                 print("Full PDF URL:", full_resource_url)
               

#     else:
#         print(f"Error {response1.status_code} for URL: {new_data}")    





# import json
# import mysql.connector
# from curl_cffi import requests
# from parsel import Selector
# from urllib.parse import urljoin

# cookies = {
#     'username': '',
#     'cart': '',
#     'cart_freeze': 'false',
#     'quote': '',
#     'session_id': '8b419a711f457e26ccab354d708f87e6',
#     '_gid': 'GA1.2.927619130.1781782991',
#     '_ga_2W2T3M6RN3': 'GS2.2.s1781782990$o1$g0$t1781782990$j60$l0$h0',
#     '_ga': 'GA1.1.11933542.1781781674',
#     '_session': 'N1k1OUZJMXpoa2hhbHgxUWhoRlMwOWo2b0MySFdwdmNSaXB6ZnBZMVAyVU92MFRWeVRqZ3c1Wjh1WGlJVEN6Q3BLTlFUSGlnNFlGNVR6MXFCV2dJVnc9PS0tRWtoM3plZmFYVk9kbFN2eTlzYkU5UT09--d96f18ae16cbe4cf208d9f6b134240f05f90710c',
#     '_ga_G4ENPJ5RV1': 'GS2.1.s1781786087$o2$g0$t1781786089$j58$l0$h0',
# }

# headers = {
#     'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
#     'Accept-Language': 'en-US,en;q=0.9',
#     'Cache-Control': 'max-age=0',
#     'Connection': 'keep-alive',
#     'If-None-Match': 'W/"c357beb204a509d534dd70dd4ac8fdb9"',
#     'Referer': 'https://www.pololu.com/category/76/3pi-robots-and-accessories',
#     'Sec-Fetch-Dest': 'document',
#     'Sec-Fetch-Mode': 'navigate',
#     'Sec-Fetch-Site': 'same-origin',
#     'Sec-Fetch-User': '?1',
#     'Upgrade-Insecure-Requests': '1',
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/149.0.0.0 Safari/537.36',
#     'sec-ch-ua': '"Google Chrome";v="149", "Chromium";v="149", "Not)A;Brand";v="24"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"Windows"',
# }

# def get_connection():
#     return mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="actowiz",
#         database="pololu_db"
#     )

# def get_product_urls():
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("SELECT product_url FROM category_products WHERE status = 0")
#     data = cursor.fetchall()

#     cursor.close()
#     conn.close()

#     return [i[0] for i in data]


# def create_table():
#     conn = get_connection()
#     cursor = conn.cursor()
#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS pololu_products (
#         id INT AUTO_INCREMENT PRIMARY KEY,
#         name TEXT,
#         sku VARCHAR(100),
#         brand TEXT,
#         description LONGTEXT,
#         image TEXT,
#         price VARCHAR(100),
#         currency VARCHAR(20),
#         url TEXT,
#         availability TEXT,
#         bullet_specs LONGTEXT,
#         volume_pricing LONGTEXT,
#         detailed_specs LONGTEXT,
#         resource_url TEXT
#     )
#     """)
#     conn.commit()
#     cursor.close()
#     conn.close()

# def insert_data(data):
#     conn = get_connection()
#     cursor = conn.cursor()
#     query = """
#     INSERT INTO pololu_products (
#         name, sku, brand, description, image, price, currency,
#         url, availability, bullet_specs, volume_pricing,
#         detailed_specs, resource_url
#     ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
#     """
#     values = (
#         data.get("name"),
#         data.get("sku"),
#         json.dumps(data.get("brand")),
#         data.get("description"),
#         data.get("image"),
#         data.get("price"),
#         data.get("currency"),
#         data.get("url"),
#         data.get("availability"),
#         json.dumps(data.get("bullet_specs")),
#         json.dumps(data.get("volume_pricing")),
#         json.dumps(data.get("detailed_specs")),
#         data.get("resource_url")
#     )
#     cursor.execute(query, values)
#     conn.commit()
#     cursor.close()
#     conn.close()

# final_data = {}

# response = requests.get(
#     'https://www.pololu.com/product/3760',
#     cookies=cookies,
#     headers=headers,
#     impersonate="chrome120"
# )

# if response.status_code == 200:
#     html_data = Selector(text=response.text)

#     script = html_data.xpath("//script[contains(text(),'sku')]/text()").getall()

#     if script:
#         json_text = script[-1]
#         data = json.loads(json_text)

#         final_data.update({
#             "name": data.get("name"),
#             "sku": data.get("sku"),
#             "brand": data.get("brand"),
#             "description": data.get("description"),
#             "image": data.get("image"),
#             "price": data.get("offers", {}).get("price"),
#             "currency": data.get("offers", {}).get("priceCurrency"),
#             "url": data.get("offers", {}).get("URL"),
#             "availability": data.get("offers", {}).get("availability"),
#         })

#     specs_list = []
#     specs = html_data.xpath("//h3[contains(normalize-space(),'Specifications')]/following-sibling::ul[1]/li")
#     for li in specs:
#         text = " ".join(li.xpath(".//text()").getall()).strip()
#         specs_list.append(text)

#     final_data["bullet_specs"] = specs_list

#     price = html_data.xpath("//table[contains(@class,'pricing')]//td/text()").getall()
#     price = [i.strip() for i in price if i.strip()]

#     price_dict = {}
#     for i in range(0, len(price) - 1, 2):
#         price_dict[price[i]] = price[i + 1]

#     final_data["volume_pricing"] = price_dict

#     pages = ["specs", "resources"]

#     sku = final_data.get("sku")

#     for i in pages:
#         new_url = f"https://www.pololu.com/product/{sku}/{i}"
#         r = requests.get(new_url, cookies=cookies, headers=headers, impersonate="chrome120")

#         if r.status_code == 200:
#             space_data = Selector(text=r.text)

#             if i == "specs":
#                 keys = space_data.xpath("//table[contains(@class,'specifications')]//tr//th//text()").getall()
#                 values = space_data.xpath("//table[contains(@class,'specifications')]//tr//td//text()").getall()

#                 final_data["detailed_specs"] = {k.strip().rstrip(":"): v.strip() for k, v in zip(keys, values)}

#             elif i == "resources":
#                 resource_path = space_data.xpath("//ul[contains(@class,'resources attached_files')]//a/@href").get()
#                 if resource_path:
#                     final_data["resource_url"] = urljoin("https://www.pololu.com", resource_path)

#     print(json.dumps(final_data, indent=4))

#     create_table()
#     insert_data(final_data)

# else:
#     print(response.status_code)




from curl_cffi import requests
from parsel import Selector
import mysql.connector
import json
from urllib.parse import urljoin
import os
import gzip
import re

save_folder = r"D:\pagesave\pololu"

def write_html_direct_gzip(data, file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with gzip.open(file_path, "wb") as f:
        f.write(data)


def url_to_filename(url):
    clean = re.sub(r"[^a-zA-Z0-9]", "_", url)
    return f"{clean}.html.gz"

cookies = {
    'username': '',
    'cart': '',
    'cart_freeze': 'false',
    'quote': '',
    'session_id': '8b419a711f457e26ccab354d708f87e6',
    '_gid': 'GA1.2.927619130.1781782991',
    '_ga_2W2T3M6RN3': 'GS2.2.s1781782990$o1$g0$t1781782990$j60$l0$h0',
    '_ga': 'GA1.1.11933542.1781781674',
    '_session': 'N1k1OUZJMXpoa2hhbHgxUWhoRlMwOWo2b0MySFdwdmNSaXB6ZnBZMVAyVU92MFRWeVRqZ3c1Wjh1WGlJVEN6Q3BLTlFUSGlnNFlGNVR6MXFCV2dJVnc9PS0tRWtoM3plZmFYVk9kbFN2eTlzYkU5UT09--d96f18ae16cbe4cf208d9f6b134240f05f90710c',
    '_ga_G4ENPJ5RV1': 'GS2.1.s1781786087$o2$g0$t1781786089$j58$l0$h0',
}

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'en-US,en;q=0.9',
    'Cache-Control': 'max-age=0',
    'Connection': 'keep-alive',
    'If-None-Match': 'W/"c357beb204a509d534dd70dd4ac8fdb9"',
    'Referer': 'https://www.pololu.com/category/76/3pi-robots-and-accessories',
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


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="pololu_db"
    )


def get_product_urls():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT product_url FROM category_products WHERE status = 0")
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    return [i[0] for i in data]


def update_status(product_url):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE category_products SET status = 1 WHERE product_url = %s",
        (product_url,)
    )

    conn.commit()
    cursor.close()
    conn.close()


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pololu_products (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name TEXT,
        sku VARCHAR(100),
        brand TEXT,
        description LONGTEXT,
        image TEXT,
        price VARCHAR(100),
        currency VARCHAR(20),
        url TEXT,
        availability TEXT,
        bullet_specs LONGTEXT,
        volume_pricing LONGTEXT,
        detailed_specs LONGTEXT,
        resource_url TEXT
    )
    """)

    conn.commit()
    cursor.close()
    conn.close()


def insert_data(data):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO pololu_products (
        name, sku, brand, description, image, price, currency,
        url, availability, bullet_specs, volume_pricing,
        detailed_specs, resource_url
    ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        data.get("name"),
        data.get("sku"),
        json.dumps(data.get("brand")),
        data.get("description"),
        data.get("image"),
        data.get("price"),
        data.get("currency"),
        data.get("url"),
        data.get("availability"),
        json.dumps(data.get("bullet_specs")),
        json.dumps(data.get("volume_pricing")),
        json.dumps(data.get("detailed_specs")),
        data.get("resource_url")
    )

    cursor.execute(query, values)
    conn.commit()
    cursor.close()
    conn.close()


def scrape_product(url):

    final_data = {}

    response = requests.get(
        url,
        cookies=cookies,
        headers=headers,
        impersonate="chrome120"
    )

    if response.status_code != 200:
        return None

    html_data = Selector(text=response.text)
    filename = url_to_filename(url)
    file_path = os.path.join(save_folder, filename)
    write_html_direct_gzip(response.content, file_path)

    script = html_data.xpath("//script[contains(text(),'sku')]/text()").getall()

    if script:
        data = json.loads(script[-1])

        final_data.update({
            "name": data.get("name"),
            "sku": data.get("sku"),
            "brand": data.get("brand"),
            "description": data.get("description"),
            "image": data.get("image"),
            "price": data.get("offers", {}).get("price"),
            "currency": data.get("offers", {}).get("priceCurrency"),
            "url": data.get("offers", {}).get("URL"),
            "availability": data.get("offers", {}).get("availability"),
        })

    specs_list = []
    specs = html_data.xpath("//h3[contains(normalize-space(),'Specifications')]/following-sibling::ul[1]/li")

    for li in specs:
        text = " ".join(li.xpath(".//text()").getall()).strip()
        specs_list.append(text)

    final_data["bullet_specs"] = specs_list

    price = html_data.xpath("//table[contains(@class,'pricing')]//td/text()").getall()
    price = [i.strip() for i in price if i.strip()]

    price_dict = {}
    for i in range(0, len(price) - 1, 2):
        price_dict[price[i]] = price[i + 1]

    final_data["volume_pricing"] = price_dict

    sku = final_data.get("sku")

    for i in ["specs", "resources"]:
        new_url = f"https://www.pololu.com/product/{sku}/{i}"

        r = requests.get(
            new_url,
            cookies=cookies,
            headers=headers,
            impersonate="chrome120"
        )

        if r.status_code == 200:
            space_data = Selector(text=r.text)

            if i == "specs":
                keys = space_data.xpath("//table[contains(@class,'specifications')]//tr//th//text()").getall()
                values = space_data.xpath("//table[contains(@class,'specifications')]//tr//td//text()").getall()

                final_data["detailed_specs"] = {
                    k.strip().rstrip(":"): v.strip()
                    for k, v in zip(keys, values)
                }

            elif i == "resources":
                resource_path = space_data.xpath("//ul[contains(@class,'resources attached_files')]//a/@href").get()
                if resource_path:
                    final_data["resource_url"] = urljoin("https://www.pololu.com", resource_path)

    return final_data


if __name__ == "__main__":

    create_table()

    urls = get_product_urls()

    print("Pending products:", len(urls))

    for url in urls:

        print("Scraping:", url)

        data = scrape_product(url)

        if data:
            insert_data(data)
            update_status(url)

    print("DONE ✔")