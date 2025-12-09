"""
Script to fetch race results from RaceRoster API.
Documentation: https://developers.raceroster.com/docs/api/results/#tag/Results/operation/Get%20Results
"""

import requests
from typing import Optional, Dict, Any
import json


class RaceRosterAPI:
    """Client for interacting with RaceRoster API."""
    
    BASE_URL = "https://api.raceroster.com/v1"
    
    def __init__(self, api_key: str):
        """
        Initialize the RaceRoster API client.
        
        Args:
            api_key: Your RaceRoster API key
        """
        self.api_key = api_key
        self.headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
    
    def get_results(
        self,
        event_id: Optional[int] = None,
        race_id: Optional[int] = None,
        page: int = 1,
        per_page: int = 100
    ) -> Dict[str, Any]:
        """
        Get race results from RaceRoster API.
        
        Args:
            event_id: Filter by event ID
            race_id: Filter by race ID
            page: Page number for pagination
            per_page: Number of results per page (max 100)
            
        Returns:
            Dictionary containing API response with results
        """
        endpoint = f"{self.BASE_URL}/results"
        
        params = {
            "page": page,
            "per_page": min(per_page, 100)
        }
        
        if event_id:
            params["event_id"] = event_id
        if race_id:
            params["race_id"] = race_id
        
        try:
            response = requests.get(endpoint, headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching results: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            raise


def main():
    """Main function to demonstrate API usage."""
    
    # TODO: Replace with your actual API key
    API_KEY = "your_api_key_here"
    
    # Initialize the API client
    client = RaceRosterAPI(API_KEY)
    
    # Example 1: Get all results (first page)
    print("Fetching race results...")
    try:
        results = client.get_results(page=1, per_page=10)
        print(f"\nFound {len(results.get('data', []))} results")
        print(json.dumps(results, indent=2))
    except Exception as e:
        print(f"Failed to fetch results: {e}")
    
    # Example 2: Get results for a specific event
    # Uncomment and modify with actual event_id
    # results = client.get_results(event_id=12345, page=1, per_page=50)
    
    # Example 3: Get results for a specific race
    # Uncomment and modify with actual race_id
    # results = client.get_results(race_id=67890, page=1, per_page=50)


if __name__ == "__main__":
    main()