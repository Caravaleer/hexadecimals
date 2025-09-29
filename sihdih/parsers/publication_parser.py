# parsers/publication_parser.py
from bs4 import BeautifulSoup
from typing import List, Dict

def parse_arxiv_xml(xml_data: str) -> List[Dict]:
    """
    Parses the raw XML from the arXiv API into a structured list of dictionaries.

    Args:
        xml_data (str): The XML content as a string.

    Returns:
        List[Dict]: A list where each dictionary represents a publication.
    """
    if not xml_data:
        return []

    soup = BeautifulSoup(xml_data, 'lxml-xml') # Use the lxml-xml parser
    entries = soup.find_all('entry')
    
    publications = []
    for entry in entries:
        title = entry.find('title').text.strip()
        # Get all author names
        authors = [author.find('name').text for author in entry.find_all('author')]
        summary = entry.find('summary').text.strip()
        published_date = entry.find('published').text
        article_link = entry.find('id').text
        
        publications.append({
            "source": "arXiv",
            "title": title,
            "authors": ", ".join(authors),
            "summary": summary,
            "published_date": published_date,
            "link": article_link,
            "type": "Publication"
        })
        
    return publications