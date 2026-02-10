from datetime import datetime


def get_years_diff():
    dob = datetime.strptime(
        input("What is your chosen date (DD-MM-YYYY)? "), "%d-%m-%Y")
    timedelta = datetime.today() - dob
    print(timedelta.days // 365)


get_years_diff()
