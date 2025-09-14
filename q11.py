import sys
import requests
from bs4 import BeautifulSoup #parses the HTML into a tree structure

def strip_html(url):
    try:
        response = requests.get(url) #this sends an HTTP GET request to fetch the webpage
        response.raise_for_status()  # Raise error if request fails
    except Exception as e:
        print(f"Error fetching URL: {e}")
        return

    # Parse HTML and extract text
    soup = BeautifulSoup(response.text, "html.parser")
    text = soup.get_text(separator="\n", strip=True)

    print(text)


if __name__ == "__main__":
    if len(sys.argv) < 2: #list of command-line arguments.
        print("Usage: python q11.py <URL>") #if the url is not passed it jut tells the instructions on how to pass a url so that it can be paresed
    else:
        url = sys.argv[1] #if the url is not passed it jut tells the instructions on how to pass a url so that it can be paresed
        strip_html(url)


#most of the code by chatgpt for syntax and good explanation