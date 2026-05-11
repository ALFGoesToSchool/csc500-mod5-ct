"""
CSC500 Module 5 - Part 2: Bookstore Points Calculator
Author: Andrew Friedrich
Date: May 17, 2026

Asks the user how many books they purchased this month and
reports the points earned in the CSU Global Bookstore book club.

Point tiers (inclusive ranges):
    0 books         -> 0 points
    1 to 2 books    -> 5 points
    3 to 4 books    -> 15 points
    5 to 6 books    -> 30 points
    7 or more books -> 60 points
"""


def calculate_points(books):
    """Return the number of points earned for a given book count."""
    if books <= 0:
        return 0
    elif books <= 2:
        return 5
    elif books <= 4:
        return 15
    elif books <= 6:
        return 30
    else:
        return 60


def main():
    print("CSU Global Bookstore - Book Club Points")
    print("-" * 40)

    while True:
        try:
            books = int(input("Enter the number of books purchased this month: "))
            if books < 0:
                print("Number of books cannot be negative. Please try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    points = calculate_points(books)

    print(f"\nBooks purchased: {books}")
    print(f"Points awarded:  {points}")


if __name__ == "__main__":
    main()
