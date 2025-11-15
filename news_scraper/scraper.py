import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def scrape_news():
    # URL of the news website to scrape
    url = "https://www.bbc.com/news"

    # Send a GET request to the website
    response = requests.get(url)

    # Check if the request was successful
    if response.status_code == 200:
        # Parse the HTML content of the page
        soup = BeautifulSoup(response.content, "html.parser")

        # Find all the headlines, which are in <h2> tags within <a> tags
        headlines = soup.find_all("a")

        # Print the headlines and their links
        for headline in headlines:
            headline_text = headline.find("h2")
            if headline_text:
                link = headline.get("href")
                if link:
                    # Make the URL absolute
                    absolute_link = urljoin(url, link)
                    print(f"Headline: {headline_text.text.strip()}")
                    print(f"Link: {absolute_link}\n")
    else:
        print("Failed to retrieve the webpage.")

if __name__ == "__main__":
    scrape_news()
