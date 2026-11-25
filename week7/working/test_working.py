import re
import sys


def main():
    hours = input("Hours: ")
    print(convert(hours))

def convert_time(hour, minute, period):
    hour = int(hour)
    minute = int(minute)

    if not (1<=hour<=12):
        raise ValueError

    if not (0<=minute<=59):
        raise ValueError

    if period == "AM":
        if hour == 12:
            hour = 0
    else: # PM
        if hour != 12:
            hour += 12

    return f"{hour:02}:{minute:02}"

def convert(s):
    match = re.search(r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$",s)
    if not match:
        raise ValueError
    h1, m1, p1, h2, m2, p2 = match.groups()

    m1 = m1 or "00"
    m2 = m2 or "00"

    start = convert_time(h1, m1, p1)
    end = convert_time(h2, m2, p2)

    return f"{start} to {end}"

if __name__ == "__main__":
    main()
