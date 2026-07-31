def validate_email(email):
    if email.count('@') != 1:
        print('Invalid email')
    elif " " in email:
        print('Invalid email')
    elif email.find('@') == 0:
        print('Invalid email')
    elif "." not in email[email.find("@"):]:
        print('Invalid email')
    elif not(email.endswith(".com") or email.endswith(".org") or email.endswith(".edu")):
        print('Invalid email')
    for ch in email:
        if ch.isupper():
            print('Invalid email')
            break
    else:
        print('Valid email')

email = input('Enter email: ')
validate_email(email)
    