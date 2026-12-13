"""A leap year (in the Gregorian calendar."""
def leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
    pass