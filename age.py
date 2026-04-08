from datetime import datetime


def main():
    target_date = get_valid_date()
    current_date = datetime.today()
    difference = abs(current_date - target_date)
    print(difference.days//365)


# Function loops until it gets a valid input from user
def get_valid_date():
    while True:
        try:
            date = datetime.strptime(
                input("Please enter a target date in the format DD-MM-YYYY: "), "%d-%m-%Y")
            return date
        except:
            print("Sorry... that is not a valid date.")


if __name__ == "__main__":
    main()
