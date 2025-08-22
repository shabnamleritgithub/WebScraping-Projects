import requests
from bs4 import BeautifulSoup
import pandas as pd

# Example website for scraping practice
url = "https://quotes.toscrape.com/"

response = requests.get(url)
html_content = response.text

# Parse HTML
soup = BeautifulSoup(html_content, "html.parser")

# Extract quotes and authors
quotes = soup.find_all("span", class_="text")
authors = soup.find_all("small", class_="author")

# Prepare data
data = []
for q, a in zip(quotes, authors):
    data.append({"Quote": q.text, "Author": a.text})

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("quotes.csv", index=False)

print("Quotes saved to quotes.csv")
