print('------------------------')
print('------------------------')
print('CreationFactoDesigns LLC')
print('------------------------')
print('------------------------')

first_name = input('Enter first name: ').strip().title()
last_name = input('Enter last name: ').strip().title()
email = input('Enter email: ').strip().lower()
phone = input('Enter phone number: ').strip()


print('------------------------')
print('------------------------')
print('CUSTOMER PROFILE')
print('------------------------')
print('------------------------')

name = f'{first_name} {last_name}'

print(f'Name: {name}')
print(f'Email: {email}')
print(f'Phone: {phone}')

print('Customer successfully registered!')