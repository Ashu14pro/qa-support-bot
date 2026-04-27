import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def crawl_website(start_url, max_pages=10):
    visited = set()
    pages = []

    def crawl(url):
        if url in visited or len(visited) >= max_pages:
            return

        visited.add(url)

        try:
            response = requests.get(url, timeout=10)
            if response.status_code != 200:
                return

            soup = BeautifulSoup(response.text, "html.parser")

            for tag in soup(["script", "style", "nav", "footer"]):
                tag.decompose()

            text = soup.get_text(separator=" ", strip=True)

            pages.append({
                "url": url,
                "text": text
            })

            for link in soup.find_all("a", href=True):
                full_url = urljoin(start_url, link["href"])

                if urlparse(full_url).netloc == urlparse(start_url).netloc:
                    crawl(full_url)

        except Exception as e:
            print(f"Error crawling {url}: {e}")

    crawl(start_url)
    return pages