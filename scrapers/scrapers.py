# This file contains some final versions of methods to be used in web scraping. 
# Package imports
import re

import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin



# Method 1: A method to scrape a webpage and return a BeautifulSoup object.
# The method to parse a webpage 
def scrape_page(url: str): 
    """This function allows to scrape a webpage properly and to handle some Exceptions

    Args:
        url (str): The URL of the webpage to scrape
    """
    # Get the webpage content 
    try:
        response = requests.get(
            url=url,
            timeout=5,
            allow_redirects=True,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()

    # Handling exceptions 
    except requests.exceptions.HTTPError as e: 
        print(f"HTTP error: {e}")
        return None
        
    except requests.exceptions.ConnectionError as e: 
        print(f"Connection error: {e}")
        return None
    except requests.exceptions.Timeout as e: 
        print(f"Timeout error: {e}")
        return None
    except requests.exceptions.RequestException as e: 
        print(f"Request exception: {e}")
        return None 
    
    # Content check 
    if not response.text or not response.text.strip(): 
        print("Page was reached but returned empty content")
        return None
    
    # Parsing the webpage content
    try:
        bs = BeautifulSoup(response.text, "lxml") 

        if bs is None or bs.body is None:
            print("Parsing failed - no body found")
            return None 

        print(f"Successfully parsed the page: {url}")
        return bs 
    except Exception as e: 
        print(f"Parsing error: {e}")
        return None
    

# Method 2: A method to get the title of a webpage given its URL.

# The Book methods
def get_tag(bs: BeautifulSoup, tag: str = "h1"):
    """Getting any atribute in the webpage

    Args:
        bs (BeautifulSoup): the parsed webpage
        tag (str, optional): the tag to get. Defaults to "h1".

    Returns:
        (str, None): The text content of the specified tag or None if not found
    """


    try:
        data = bs.find(tag)
        data =  data.get_text() if data else None
    except AttributeError as e:
        print(f"Attribute error: {e}")
        return None
    
    return data


def get_all_links(url: str, criteria: str = "http") -> list:
    """Getting all the refered links in a website

    Args:
        url (str): The URL of the website to crawl
        criteria (str, optional): Formating the expected links. Defaults to "http".

    Returns:
        list: A list of links that match the criteria
    """


    bs = scrape_page(url)
    return [link.get("href") for link in bs.find_all("a", href=re.compile(f"{criteria}"))]



# Retrieves a list of all Internal links found on a page
def get_internal_links(bs, url): 
    netloc = urlparse(url).netloc
    scheme = urlparse(url).scheme

    internal_links = set()
    if bs is None:
        print(f"Failed to retrieve the page for {url}")
        return []

    for link in bs.find_all("a", href=True):
        href = link.attrs["href"].strip()
        if not href or href.startswith("#") or href.startswith("mailto:"):
            continue

        absolute_url = urljoin(scheme + "://" + netloc, href)
        if urlparse(absolute_url).netloc == netloc:
            internal_links.add(absolute_url)

    return list(internal_links)

def get_external_links(bs, url):
    netloc = urlparse(url).netloc

    external_links = set()
    if bs is None:
        print(f"Failed to retrieve the page for {url}")
        return []
    
    for link in bs.find_all("a", href=True):
        href = link.attrs["href"].strip()
        if not href or href.startswith("#") or href.startswith("mailto:"):
            continue

        parsed_url = urlparse(href)
        if parsed_url.netloc and parsed_url.netloc != netloc:
            external_links.add(href)

    return list(external_links)