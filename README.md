# Web Scraping - Top Data Analytics Firms 📊

This project contains a Python script to extract (scrape) information about top Data Analytics firms listed on Clutch.co.

## Project Overview

The goal is to gather key information about analytics companies. Due to the target website's advanced anti-scraping measures (like dynamic URLs, CAPTCHAs, and layout changes), this project uses a robust hybrid approach:

1.  **Manual HTML Fetching**: The user manually accesses the live page in a browser, bypassing any security checks.
2.  **Automated Parsing**: A Python script reads the locally saved HTML file to parse the data, ensuring reliability and speed.

This method separates the challenge of accessing the page from the task of extracting the data.

## Features ✨

The script extracts the following data for each company:

* **Company Name**: The name of the firm.
* **Company URL**: The link to the company's official website.
* **Company Geo**: The location (city/country) of the firm.
* **Company Email**: The contact email address of the firm (if available on the page).

## How to Use 🚀

### Prerequisites

* Python 3.x
* The `beautifulsoup4` library.

### Installation

1.  Clone this repository:
    ```bash
    git clone [YOUR_REPOSITORY_URL]
    cd [YOUR_REPOSITORY_NAME]
    ```

2.  Install the required dependency:
    ```bash
    pip install beautifulsoup4
    ```

### Execution

The process is done in two main steps:

**Step 1: Manually Save the Page HTML**

1.  Open your web browser and navigate to the Clutch Analytics page. The URL may change, but the last known working link is:
    * **https://clutch.co/it-services/analytics**
2.  Once the page with the list of companies is fully loaded, right-click on a blank area and select **"Inspect"**.
3.  In the Developer Tools panel that opens, go to the "Elements" tab.
4.  Right-click on the `<html>` tag at the very top of the code.
5.  Go to **Copy** -> **"Copy outerHTML"**.
6.  In the project folder, create a new file named `clutch.html` and paste the entire copied code into it. Save the file.

**Step 2: Run the Python Script**

With the `clutch.html` file saved in the project folder, run the script from your terminal:

```bash
python scraper.py
```

The script will read the local HTML file, parse the data, and generate a `companies_data.csv` file in the same directory.

### Output Example (`companies_data.csv`)

| Company Name | Company URL              | Company Geo   | Company Email |
| ------------ | ------------------------ | ------------- | ------------- |
| fusepoint    | https://www.fusepoint... | San Diego, CA | N/A           |
| Edvantis     | https://www.edvantis.com | Lviv, Ukraine | N/A           |
| ...          | ...                      | ...           | ...           |