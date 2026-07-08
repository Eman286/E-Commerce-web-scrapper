# -*- coding: utf-8 -*-
"""
Created on Tue Jul  7 09:19:32 2026

@author: Usee
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. Website URL aur Request
url = "http://books.toscrape.com/"
response = requests.get(url)

all_titles = []
all_prices = []

if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    books = soup.find_all('article', class_='product_pod')
    
    print(f"Total {len(books)} books mili hain. Data extract ho raha hai...\n")
    
    for book in books:
        # Title nikalna
        title = book.find('h3').find('a')['title']
        
        # Price nikalna aur fuzool 'Â' ko hatana
        price = book.find('p', class_='price_color').text
        price = price.replace('Â', '') # Yeh line 'Â' ko khatam kar degi
        
        all_titles.append(title)
        all_prices.append(price)
        
    data = {
        'Book Title': all_titles,
        'Price': all_prices
    }
    df = pd.DataFrame(data)
    
    # CSV save karte waqt encoding set karna taake Excel mai £ sahi dikhe
    df.to_csv('books_data.csv', index=False, encoding='utf-8-sig')
    print("Mubarak ho! 'books_data.csv' file bilkul saaf data ky sath ban gayi hai.")

else:
    print("Website sy response nahi mila.")