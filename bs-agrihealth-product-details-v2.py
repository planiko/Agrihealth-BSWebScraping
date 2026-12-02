import requests
from bs4 import BeautifulSoup
import csv

# Function to scrape product details
def scrape_product(url):
    # Send a GET request to the URL
    response = requests.get(url)

    # Parse the HTML content
    soup = BeautifulSoup(response.content, 'html.parser')

    # Extract product name
    try:
        product_name = soup.find('div', class_='product-name').h1.text
    except AttributeError:
        product_name = "not found"

    # Extract brand
    try:
        brand = soup.find('div', class_='manufacturers').find('span', class_='value').a.text
    except AttributeError:
        brand = "not found"

    # Extract SKU
    try:
        sku = soup.find('div', class_='sku').find('span', class_='value').text
    except AttributeError:
        sku = "not found"

    # Extract short description
    try:
        short_description = str(soup.find('div', class_='short-description'))
    except AttributeError:
        short_description = "not found"

    # Extract full description
    try:
        full_description = str(soup.find('div', class_='full-description'))
    except AttributeError:
        full_description = "not found"

    # Extract tags
    try:
        tags = ', '.join([tag.a.text.strip() for tag in soup.find('div', class_='product-tags-list').find_all('li', class_='tag')])
    except AttributeError:
        tags = "not found"

    # Extract image div
    try:
        image_div = str(soup.find('div', class_='gallery sevenspikes-cloudzoom-gallery'))
    except AttributeError:
        image_div = "not found"

    return product_name, brand, sku, short_description, full_description, tags, image_div

# Read URLs from the input CSV file
input_file = 'bs-agrihealth-product-urls.csv'
output_file = 'bs-agrihealth-product-details-v2.csv'

with open(input_file, 'r', encoding='utf-8') as infile, open(output_file, 'w', newline='', encoding='utf-8') as outfile:
    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    # Skip the header row in the input file
    next(reader)

    # Write the headers to the output file
    headers = ['Product Name', 'Brand', 'SKU', 'Short Description', 'Full Description', 'Tags', 'Image Div']
    writer.writerow(headers)

    # Iterate through the URLs and scrape the product details
    for row in reader:
        url = row[0]
        product_details = scrape_product(url)
        writer.writerow(product_details)
        print(f'Product details saved for URL: {url}')

print('All product details saved to CSV file.')
