# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.

    #Counts the number of valid email addresses in a list.
    #Non-string and invalid entries are ignored.
    #Email validation is done using a practical regular
    #expression that enforces common constraints such as:
    #- presence of a single '@' symbol
    #- valid local and domain parts
    #- no leading or consecutive dots
    #- valid top-level domain
    #- maximum email length of 254 characters
import re

def count_valid_emails(emails):
    if not isinstance(emails, list):
        raise TypeError("Input must be a list")

    count = 0

    email_pattern = re.compile(
        r'^(?!\.)(?!.*\.\.)'              
        r'[a-zA-Z0-9._%+-]{1,64}'         
        r'@'
        r'(?!-)[a-zA-Z0-9-]+'             
        r'(\.[a-zA-Z0-9-]+)*'
        r'(?<!-)'
        r'\.[a-zA-Z]{2,}$'     
    )

    for email in emails:

        if not isinstance(email, str):
            continue

        email = email.strip() 

        if len(email) > 254:
            continue

        if email_pattern.match(email):
            count += 1

    return count
