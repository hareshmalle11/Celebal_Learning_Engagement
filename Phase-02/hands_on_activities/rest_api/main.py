from pathlib import Path

import pandas as pd
import requests


API_URL = "https://jsonplaceholder.typicode.com/posts"
OUTPUT_FILE = Path(__file__).parent / "posts.csv"


def main():
    # Request a list of example posts from the public REST API.
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    posts = response.json()

    # Convert the API's JSON data into a Pandas table.
    posts_table = pd.DataFrame(posts)

    # Save the table to a CSV file so it can be reused later.
    posts_table.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved {len(posts_table)} posts to {OUTPUT_FILE}")

    # Read the CSV back and show its field names and first few rows.
    saved_posts = pd.read_csv(OUTPUT_FILE)
    print("\nCSV fields:")
    print(", ".join(saved_posts.columns))
    print("\nFirst five posts:")
    print(saved_posts[["id", "userId", "title"]].head().to_string(index=False))


if __name__ == "__main__":
    main()