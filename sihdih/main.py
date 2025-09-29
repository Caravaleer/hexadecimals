# main.py
import pandas as pd
from collectors import publication_collector
from parsers import publication_parser

def run_pipeline(technology_keyword: str):
    """
    Runs the full data collection and processing pipeline for a given technology.
    
    Args:
        technology_keyword (str): The keyword to search for (e.g., "Quantum Computing").
    """
    print(f"🚀 Starting data intelligence pipeline for: '{technology_keyword}'")
    
    # --- Step 1: Collect Publication Data ---
    arxiv_xml_data = publication_collector.get_arxiv_data(technology_keyword)
    
    # --- Step 2: Parse Publication Data ---
    publications = publication_parser.parse_arxiv_xml(arxiv_xml_data)
    
    # --- Step 3 (Future): Add more collectors and parsers ---
    # For example:
    # google_patent_html = patent_collector.get_google_patent_data(technology_keyword)
    # patents = patent_parser.parse_google_patent_html(google_patent_html)
    # all_data = publications + patents
    all_data = publications # For now, we only have publications
    
    if not all_data:
        print("No data collected. Exiting.")
        return

    # --- Step 4: Convert to DataFrame and Save ---
    df = pd.DataFrame(all_data)
    
    # Create a filename-safe version of the keyword
    filename_keyword = technology_keyword.replace(" ", "_").lower()
    output_path = f"data/{filename_keyword}_intelligence_report.csv"
    
    df.to_csv(output_path, index=False)
    
    print(f"\n✅ Pipeline complete! {len(df)} records saved to '{output_path}'")
    print("\nSample of the collected data:")
    print(df.head())


if __name__ == "__main__":
    # The keyword for the technology you want to analyze
    TECH_KEYWORD = "Quantum"
    run_pipeline(TECH_KEYWORD)