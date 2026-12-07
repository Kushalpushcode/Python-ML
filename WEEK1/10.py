
import re

email = input("Enter Email ID: ")
mobile = input("Enter Mobile Number: ")

email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

mobile_pattern = r'^[6-9][0-9]{9}$'

if re.match(email_pattern, email):
    print("Valid Email ID")
else:
    print("Invalid Email ID")

if re.match(mobile_pattern, mobile):
    print("Valid Mobile Number")
else:
    print("Invalid Mobile Number")
