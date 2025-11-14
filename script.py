import requests

BASE_URL = "https://simple-books-api.click/books/"

def fetch_and_filter():
    # Fetch books from the Simple Books API
    try:
        response = requests.get(BASE_URL, verify=False)

        # Check if request worked
        if response.status_code == 200:
            books = response.json()
            print("Fetched books from API.")

            # Filter only available books
            available = []
            for b in books:
                if b.get("available"):
                    available.append(b)

            print("\nAvailable books:")
            for book in available:
                print(f"- {book['name']} (ID: {book['id']})")

        else:
            print("Something went wrong. Status code:", response.status_code)

    except Exception as err:
        # Catch any unexpected issue
        print("Error while fetching data:", err)


if __name__ == "__main__":
    fetch_and_filter()
