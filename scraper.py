import csv
from bs4 import BeautifulSoup

def parse_local_html():
    """
    Parses the locally saved HTML file to extract company data.
    This script works offline and avoids all bot detection.
    """
    print("Reading local file 'clutch.html'...")
    
    try:
        # We open the HTML file we saved manually
        with open('clutch.html', 'r', encoding='utf-8') as html_file:
            page_source = html_file.read()
    except FileNotFoundError:
        print("FATAL ERROR: 'clutch.html' not found. Please save the page source first.")
        return

    soup = BeautifulSoup(page_source, "html.parser")
    
    # The class name for the company rows has been updated to the one you found.
    companies = soup.find_all("li", class_="provider-list-item")

    with open('companies_data.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['Company Name', 'Company URL', 'Company Geo', 'Company Email']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        if not companies:
            print("Warning: Could not find any companies. The HTML structure may have changed or the file is incorrect.")
            return

        print(f"Found {len(companies)} companies in the HTML file. Starting extraction...")

        for i, company in enumerate(companies):
            try:
                # The selectors for the data inside each item might also need updates,
                # but these are the most likely ones based on the previous structure.
                name_tag = company.find("h3", class_="provider__title")
                name = name_tag.get_text(strip=True) if name_tag else 'N/A'

                website_tag = company.find("a", class_="website-link__item")
                website_url = website_tag['href'] if website_tag and website_tag.has_attr('href') else 'N/A'
                
                location_tag = company.find("div", class_="location") # This might also have changed
                location = location_tag.get_text(strip=True) if location_tag else 'N/A'
                
                email = 'N/A'
                # Email is often not on the list page, but we check just in case.
                email_tag = company.find('a', href=lambda href: href and 'mailto:' in href)
                if email_tag:
                    email = email_tag['href'].replace('mailto:', '').split('?')[0]

                writer.writerow({
                    'Company Name': name,
                    'Company URL': website_url,
                    'Company Geo': location,
                    'Company Email': email
                })
                print(f"({i+1}/{len(companies)}) Data saved for: {name}")
            except Exception as e:
                print(f"Error processing a company: {e}")
    
    print("\n✅ Scraping complete! Data has been saved to 'companies_data.csv'.")

if __name__ == '__main__':
    parse_local_html()