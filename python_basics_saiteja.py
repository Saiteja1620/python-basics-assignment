name=input('Enter name:')

age=int(input('Enter age:'))

height=float(input('Enter height:'))

is_student=bool(input('Are you a student (True/False)?'))



print(f'Name: {name} | Age: {age} | Height: {height} | Student: {is_student}')



print(f'Age in months: {age*12}')

print(f'Age in day: {age*365}')

print(f'The remainder when age is divided by 7 is {age%7}')

print(f'Age when raised to the power of 2 is {age**2}')