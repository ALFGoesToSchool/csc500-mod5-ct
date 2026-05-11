"""
CSC500 Module 5 - Part 1: Rainfall Calculator
Author: Andrew Friedrich
Date: May 17, 2026

Collects monthly rainfall over a user-specified number of years
using nested loops, then reports total months, total inches, and
the average rainfall per month for the period.
"""


def get_positive_int(prompt):
    """Prompt until the user enters a positive whole number."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive whole number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_non_negative_float(prompt):
    """Prompt until the user enters a number greater than or equal to 0."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("Rainfall cannot be negative. Please try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    months_of_year = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December"
    ]

    print("Rainfall Calculator")
    print("-" * 30)

    years = get_positive_int("Enter the number of years: ")

    total_rainfall = 0.0
    total_months = 0

    # Outer loop: one iteration per year
    for year in range(1, years + 1):
        print(f"\nYear {year}")
        # Inner loop: one iteration per month
        for month in months_of_year:
            rain = get_non_negative_float(f"  Inches of rain for {month}: ")
            total_rainfall += rain
            total_months += 1

    average = total_rainfall / total_months

    print("\n" + "=" * 30)
    print("Summary")
    print("=" * 30)
    print(f"Number of months: {total_months}")
    print(f"Total inches of rainfall: {total_rainfall:.2f}")
    print(f"Average rainfall per month: {average:.2f} inches")


if __name__ == "__main__":
    main()
