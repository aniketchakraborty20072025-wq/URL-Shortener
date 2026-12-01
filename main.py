import json
import random
import string
from datetime import datetime


DATA_FILE = "data.json"


# ============================================================
# DATA MANAGEMENT
# ============================================================

def load_data():
    """
    Load saved URL data from data.json.
    If the file doesn't exist or contains invalid data,
    return an empty dictionary.
    """

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return {}

    except json.JSONDecodeError:
        print("Warning: data.json is invalid. Starting with empty data.")
        return {}


def save_data(data):
    """
    Save URL data to data.json.
    """

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# ============================================================
# UTILITY FUNCTIONS
# ============================================================

def get_current_time():
    """
    Return the current date and time.
    """

    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def generate_short_code(data):
    """
    Generate a unique 6-character short code.
    """

    characters = string.ascii_letters + string.digits

    while True:
        code = ""

        for _ in range(6):
            code += random.choice(characters)

        if code not in data:
            return code


def is_valid_url(url):
    """
    Check whether the URL starts with http:// or https://.
    """

    return url.startswith("http://") or url.startswith("https://")


# ============================================================
# SHORTEN URL
# ============================================================

def shorten_url(data):
    """
    Create a shortened URL.
    """

    print("\n========== SHORTEN URL ==========")

    url = input("Enter your URL: ").strip()

    if not url:
        print("URL cannot be empty.")
        return

    if not is_valid_url(url):
        print("Invalid URL.")
        print("URL must start with http:// or https://")
        return

    short_code = generate_short_code(data)

    current_time = get_current_time()

    data[short_code] = {
        "original_url": url,
        "clicks": 0,
        "created_at": current_time,
        "last_accessed": None
    }

    save_data(data)

    print("\nURL shortened successfully!")
    print("--------------------------------")
    print("Original URL :", url)
    print("Short Code   :", short_code)
    print("Short URL    :", "http://short.local/" + short_code)
    print("Created      :", current_time)
    print("--------------------------------")


# ============================================================
# OPEN URL
# ============================================================

def open_url(data):
    """
    Retrieve a URL using its short code
    and increase the click count.
    """

    print("\n========== OPEN URL ==========")

    short_code = input("Enter short code: ").strip()

    if short_code not in data:
        print("Short code not found.")
        return

    url_data = data[short_code]

    # Increase click count
    url_data["clicks"] += 1

    # Update last accessed time
    url_data["last_accessed"] = get_current_time()

    save_data(data)

    print("\nURL found!")
    print("--------------------------------")
    print("Original URL :", url_data["original_url"])
    print("Clicks       :", url_data["clicks"])
    print("--------------------------------")

    print("\nIn a real web application,")
    print("the user would now be redirected to:")
    print(url_data["original_url"])


# ============================================================
# VIEW ANALYTICS
# ============================================================

def view_analytics(data):
    """
    Display analytics for one shortened URL.
    """

    print("\n========== URL ANALYTICS ==========")

    short_code = input("Enter short code: ").strip()

    if short_code not in data:
        print("Short code not found.")
        return

    url_data = data[short_code]

    print("\n===================================")
    print("          URL ANALYTICS")
    print("===================================")

    print("Short Code    :", short_code)
    print("Original URL  :", url_data["original_url"])
    print("Total Clicks  :", url_data["clicks"])
    print("Created At    :", url_data["created_at"])
    print("Last Accessed :", url_data["last_accessed"])

    print("===================================")


# ============================================================
# LIST ALL URLS
# ============================================================

def list_urls(data):
    """
    Display all shortened URLs.
    """

    print("\n========== ALL URLS ==========")

    if not data:
        print("No URLs have been created yet.")
        return

    for number, (short_code, url_data) in enumerate(data.items(), start=1):

        print(f"\nURL #{number}")
        print("--------------------------------")
        print("Short Code   :", short_code)
        print("Original URL :", url_data["original_url"])
        print("Clicks       :", url_data["clicks"])
        print("Created      :", url_data["created_at"])
        print("Last Access  :", url_data["last_accessed"])


# ============================================================
# DELETE URL
# ============================================================

def delete_url(data):
    """
    Delete a shortened URL.
    """

    print("\n========== DELETE URL ==========")

    short_code = input("Enter short code: ").strip()

    if short_code not in data:
        print("Short code not found.")
        return

    url = data[short_code]["original_url"]

    print("\nURL:")
    print(url)

    confirmation = input(
        "\nAre you sure you want to delete it? (y/n): "
    )

    if confirmation.lower() == "y":

        del data[short_code]

        save_data(data)

        print("URL deleted successfully.")

    else:
        print("Deletion cancelled.")


# ============================================================
# TOTAL STATISTICS
# ============================================================

def show_statistics(data):
    """
    Display overall application statistics.
    """

    print("\n========== STATISTICS ==========")

    total_urls = len(data)

    total_clicks = 0

    for url_data in data.values():
        total_clicks += url_data["clicks"]

    print("Total URLs     :", total_urls)
    print("Total Clicks   :", total_clicks)

    if total_urls > 0:
        average_clicks = total_clicks / total_urls
        print("Average Clicks :", round(average_clicks, 2))
    else:
        print("Average Clicks : 0")

    print("--------------------------------")


# ============================================================
# MENU
# ============================================================

def show_menu():
    """
    Display the main menu.
    """

    print("\n")
    print("======================================")
    print("          URL SHORTENER")
    print("======================================")
    print("1. Shorten URL")
    print("2. Open URL")
    print("3. View URL Analytics")
    print("4. List All URLs")
    print("5. Delete URL")
    print("6. Show Statistics")
    print("7. Exit")
    print("======================================")


# ============================================================
# MAIN PROGRAM
# ============================================================

def main():
    """
    Main program.
    """

    # Load previously saved data
    data = load_data()

    print("\nWelcome to URL Shortener!")

    while True:

        show_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            shorten_url(data)

        elif choice == "2":
            open_url(data)

        elif choice == "3":
            view_analytics(data)

        elif choice == "4":
            list_urls(data)

        elif choice == "5":
            delete_url(data)

        elif choice == "6":
            show_statistics(data)

        elif choice == "7":
            print("\nThank you for using URL Shortener!")
            print("Goodbye!")
            break

        else:
            print("\nInvalid option.")
            print("Please choose a number between 1 and 7.")


# ============================================================
# PROGRAM START
# ============================================================

if __name__ == "__main__":
    main()