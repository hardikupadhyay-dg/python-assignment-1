email = input("Enter email address: ")

company = email.split('@')[1].split('.')[0]

print("Company name:", company)
