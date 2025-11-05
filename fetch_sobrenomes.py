#!/usr/bin/env python3
"""
Fetch all pages from IBGE surnames API and save to a single JSON file.
"""
import json
import requests
from typing import List, Dict, Any


BASE_URL = "https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/sobrenome"


def fetch_page(session: requests.Session, page: int) -> Dict[str, Any]:
    """Fetch a single page from the API."""
    response = session.get(BASE_URL, params={"page": page}, timeout=30)
    response.raise_for_status()
    return response.json()


def fetch_all_pages() -> List[Dict[str, Any]]:
    """Fetch all pages and return all items."""
    all_items = []

    with requests.Session() as session:
        # Fetch first page to get total pages
        print("Fetching first page to determine total pages...")
        first_page = fetch_page(session, 1)
        total_pages = first_page["totalPages"]
        all_items.extend(first_page["items"])

        print(f"Total pages: {total_pages}")
        print(f"Total items expected: {first_page['count']}")

        # Fetch remaining pages
        for page in range(2, total_pages + 1):
            print(f"Fetching page {page}/{total_pages}...", end="\r")
            page_data = fetch_page(session, page)
            all_items.extend(page_data["items"])

        print(f"\nFetched {len(all_items)} items from {total_pages} pages")

    return all_items


def main():
    """Main function to fetch all data and save to JSON."""
    print("Starting to fetch surnames data from IBGE API...")

    try:
        all_items = fetch_all_pages()

        # Save to JSON file
        output_file = "sobrenomes_completo.json"
        print(f"Saving {len(all_items)} items to {output_file}...")

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(all_items, f, ensure_ascii=False, indent=2)

        print(f"Successfully saved data to {output_file}")

    except Exception as e:
        print(f"Error: {e}")
        raise


if __name__ == "__main__":
    main()
