from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
from pathlib import Path
from time import sleep

# Task 6: Scraping Structured Data

options = webdriver.ChromeOptions()
options.add_argument('--headless')

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options
)

results = []

try:
    driver.get('https://owasp.org/www-project-top-ten/')

    sleep(2)

    driver.get('https://top10.owasp.org/2025/')

    links = WebDriverWait(driver, 15).until(
        EC.presence_of_all_elements_located(
            (By.XPATH, '//article//ol/li/a')
        )
    )

    for link in links:
        title = link.text.strip()
        url = link.get_attribute('href')

        if title.startswith('A') and ':2025' in title:
            results.append({
                'Title': title,
                'Link': url
            })

finally:
    driver.quit()

print(results)
print("Number of risks found:", len(results))

# Save results to CSV

if len(results) == 10:
    df = pd.DataFrame(results)

    folder = Path(__file__).resolve().parent

    df.to_csv(folder / 'owasp_top_10.csv', index=False)

    print(df)
    print("CSV file saved successfully.")
else:
    print("Expected 10 risks. Check the extracted results.")