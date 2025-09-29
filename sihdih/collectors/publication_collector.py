# collectors/publication_collector.py
import requests
import logging

# Configure basic logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def get_arxiv_data(keyword: str, max_results: int = 20) -> str | None:
    """
    Fetches research publication data from the arXiv API based on a keyword.
    
    Args:
        keyword (str): The technology or term to search for.
        max_results (int): The maximum number of publications to fetch.

    Returns:
        str: The raw XML response from the API, or None if an error occurs.
    """
    base_url = "http://export.arxiv.org/api/query"
    # Replace spaces with '+' for the URL
    search_query = keyword.replace(" ", "+")
    
    params = {
        "search_query": f'all:"{search_query}"',
        "start": 0,
        "max_results": max_results
    }
    
    try:
        logging.info(f"Fetching publications for '{keyword}' from arXiv...")
        response = requests.get(base_url, params=params)
        response.raise_for_status()  # This will raise an HTTPError for bad responses (4xx or 5xx)
        logging.info("Successfully fetched data from arXiv.")
        return response.text
    except requests.exceptions.RequestException as e:
        logging.error(f"Failed to fetch data from arXiv: {e}")
        return None