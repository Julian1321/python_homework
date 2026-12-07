from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
from pathlib import Path


# Task 3: Extract book data
options = webdriver.ChromeOptions()
options.add_argument('--headless')

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options
)

results = []

try:
    driver.get('https://books.toscrape.com/')

    books = driver.find_elements(
        By.CSS_SELECTOR, 'article.product_pod'
    )

    print("Number of books found:", len(books))

    for book in books:
        title = book.find_element(
            By.CSS_SELECTOR, 'h3 a'
        ).get_attribute('title')

        price = book.find_element(
            By.CSS_SELECTOR, 'p.price_color'
        ).text

        rating = book.find_element(
            By.CSS_SELECTOR, 'p.star-rating'
        ).get_attribute('class').split()[-1]

        results.append({
            'Title': title,
            'Price': price,
            'Rating': rating
        })

finally:
    driver.quit()

df = pd.DataFrame(results)

print(df)

# Task 4: Write out the data to CSV and JSON
folder = Path(__file__).resolve().parent

df.to_csv(folder / 'get_books.csv', index=False)

with open(folder / 'get_books.json', 'w', encoding='utf-8') as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

print("CSV and JSON files saved successfully.")