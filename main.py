import requests
from bs4 import BeautifulSoup
import csv
import certifi
import warnings

warnings.filterwarnings("ignore", message="Unverified HTTPS request")

base_url = "https://quotes.toscrape.com"
current_url = base_url + "/page/1/"
all_data = []
page_number = 1

print("Starting web scraping...\n")

while True:
    print(f"Scraping page {page_number}...")
    response = requests.get(current_url, verify=certifi.where())  # or verify=False for testing

    if response.status_code != 200:
        print(f"Failed to access page {page_number}")
        break

    soup = BeautifulSoup(response.content, 'html.parser')
    quotes = soup.find_all('div', class_='quote')

    for quote in quotes:
        text = quote.find('span', class_='text').get_text()
        author = quote.find('small', class_='author').get_text()
        tags = quote.find('div', class_='tags')
        tag_list = [tag.get_text() for tag in tags.find_all('a', class_='tag')]
        tags_text = ', '.join(tag_list)
        all_data.append({'Page': page_number, 'Quote': text, 'Author': author, 'Tags': tags_text})

    print(f"Extracted {len(quotes)} quotes from page {page_number}")

    next_button = soup.find('li', class_='next')
    if next_button:
        next_page = next_button.find('a')['href']
        current_url = base_url + next_page
        page_number += 1
    else:
        print("\nNo more pages found. Scraping complete!")
        break

csv_file = 'quotes_data_complete.csv'
with open(csv_file, 'w', newline='', encoding='utf-8') as file:
    fieldnames = ['Page', 'Quote', 'Author', 'Tags']
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(all_data)

print(f"Data saved successfully to {csv_file}")
print(f"Total pages scraped: {page_number}")
print(f"Total quotes extracted: {len(all_data)}")
zcxgvbh j