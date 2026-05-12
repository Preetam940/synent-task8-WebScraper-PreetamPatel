# Web Scraper Project

A simple Python web scraper built using Python, Requests, and BeautifulSoup.  
This project extracts website data such as title, price, and additional content, then stores the scraped data into a JSON file.

---

## GitHub Repository

Repository Link:  
https://github.com/Preetam940/synent-task8-WebScraper-PreetamPatel.git

---

## Features

- Extracts webpage title
- Extracts price information
- Extracts additional data/content
- Handles invalid URLs and network errors
- Stores scraped data in JSON format
- Beginner-friendly project

---

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- JSON

---

## Project Structure

```bash
synent-task8-WebScraper-PreetamPatel/
│
├── main.py
├── data.json
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Preetam940/synent-task8-WebScraper-PreetamPatel.git
```

### 2. Navigate to the Project Folder

```bash
cd synent-task8-WebScraper-PreetamPatel
```

### 3. Install Required Libraries

```bash
pip install requests beautifulsoup4
```

---

## How to Run the Project

```bash
python main.py
```

## Error Handling

The project handles:

- Invalid URLs
- Network Errors
- Websites blocking scraping

Example:

```json
{
    "status": "Invalid URL or network error"
}
```

---

## Future Improvements

- Add support for scraping multiple products
- Export data into CSV format
- Add custom User-Agent headers
- Add pagination support
- Create GUI version

---

## Learning Concepts Used

- Web Scraping
- HTML Parsing
- JSON Handling
- Exception Handling
- File Handling in Python

---

## Author

Preetam Patel

GitHub:  
https://github.com/Preetam940
