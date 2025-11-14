import requests

def api_data_fetcher(url):
    page = 1

    while True:
        print(f"\nFetching page {page}...")
        response = requests.get(url, params={"page": page, "per_page": 5})

        if response.status_code != 200:
            print("Error fetching data")
            break

        data = response.json()

        if not data:  # No more pages
            print("\nNo more pages available.")
            break

        yield data  # Yield one page at a time

        page += 1


# Using GitHub public repository API (no authentication required)
url = "https://api.github.com/repositories"

for page_data in api_data_fetcher(url):
    print("Page Result:")
    print(page_data)
    print("-" * 50)
