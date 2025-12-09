"""
Script to extract race results from RaceRoster results page and save as CSV.
"""

import requests
import json
import csv
from typing import List, Dict, Any
import sys


def fetch_results(url: str) -> Dict[str, Any]:
    """
    Fetch race results from the given URL.
    
    Args:
        url: The RaceRoster results API URL
        
    Returns:
        Dictionary containing the JSON response
    """
    try:
        print(f"Fetching data from: {url}")
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        sys.exit(1)


def extract_data_section(json_data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    Extract the 'data' section from the JSON response.
    
    Args:
        json_data: The full JSON response
        
    Returns:
        List of result records
    """
    if 'data' not in json_data:
        print("Warning: 'data' key not found in JSON response")
        print(f"Available keys: {json_data.keys()}")
        return []
    
    data = json_data['data']
    print(f"Found {len(data)} results")
    return data


def flatten_dict(d: Dict[str, Any], parent_key: str = '', sep: str = '_') -> Dict[str, Any]:
    """
    Flatten a nested dictionary.
    
    Args:
        d: Dictionary to flatten
        parent_key: Parent key for nested items
        sep: Separator between nested keys
        
    Returns:
        Flattened dictionary
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            # Convert lists to comma-separated strings
            items.append((new_key, ', '.join(map(str, v)) if v else ''))
        else:
            items.append((new_key, v))
    return dict(items)


def save_to_csv(data: List[Dict[str, Any]], filename: str = 'race_results.csv'):
    """
    Save the data to a CSV file.
    
    Args:
        data: List of result dictionaries
        filename: Output CSV filename
    """
    if not data:
        print("No data to save")
        return
    
    # Flatten nested dictionaries
    flattened_data = [flatten_dict(record) for record in data]
    
    # Get all unique field names
    fieldnames = set()
    for record in flattened_data:
        fieldnames.update(record.keys())
    fieldnames = sorted(fieldnames)
    
    # Write to CSV
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(flattened_data)
        
        print(f"\nSuccessfully saved {len(data)} results to '{filename}'")
        print(f"Columns: {len(fieldnames)}")
    except IOError as e:
        print(f"Error writing CSV file: {e}")
        sys.exit(1)


def main():
    """Main function."""
    
    # RaceRoster results URL
    url = "https://results.raceroster.com/v2/api/result-events/92794/sub-events/249307/results?filter_search=&limit=1000"
    
    # Fetch the JSON data
    json_data = fetch_results(url)
    
    # Save raw JSON for reference
    print("\nSaving raw JSON data...")
    with open('race_results.json', 'w', encoding='utf-8') as f:
        json.dump(json_data, f, indent=2)
    print("Saved to 'race_results.json'")
    
    # Extract the data section
    results_data = extract_data_section(json_data)
    
    if results_data:
        # Preview first record
        print("\nPreview of first result:")
        print(json.dumps(results_data[0], indent=2))
        
        # Save to CSV
        save_to_csv(results_data, 'race_results.csv')
    else:
        print("No results found to save")


if __name__ == "__main__":
    main()