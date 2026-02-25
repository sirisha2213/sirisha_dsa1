#ZERO DIVISION
'''
try:
    num = int(input('enter number'))

    result = 10 / num

    print('result: ',result)
except ZeroDivisionError:
    print('error: cannot  divide by zero')
except ValueError:
    print('error: enter only numbers')

finally:
    print('program error')

#print even and odd
def check_num(n):
    if n % 2 == 0:
        print('even')
    else:
        print('odd')
def main():
    n = int(input('enter num:'))

    check_num(n)

main()


a = int(input('enter the num:'))
b = int(input('enter the num:'))
def maximum(a,b):
    if a > b:
        print('maximum is {a}')
    else:
        print('maximum is {b}')
def main():
    maximum(a,b)
main()

def check_grade(n):
    if n > 90:
        print('o')
    elif n > 80:
        print('a+')
    elif n > 70:
        print('a')
    elif n > 60:
        print('b+')
    elif n > 50:
        print('b')
    elif n > 40:
        print('c')
    elif n > 35:
        print('d')
    elif n < 35:
        print('f')
def main():
    n = int(input('enter the marks:'))
    check_grade(n)
main()
'''
# fee calculation
# fee calculation
def calculate_fee(course, marks):
    course = course.strip().lower()
    fee = 0 # Initialize fee
    
    if course == 'ai':
        fee = 50000
    elif course == 'web':
        fee = 40000
    elif course == 'ds':
        fee = 40000
    elif course == 'python':
        fee = 45000
    else:
        print("Invalid course entered.")
        return None

    # Apply discount logic
    if marks > 90:
        print('Discount applied: 5000')
        fee -= 5000
        
    return fee

# Input and Execution logic
course_input = input('Enter course (ai/web/ds/python): ')

try:
    marks_input = int(input('Enter marks: '))
    
    if marks_input < 0 or marks_input > 100:
        print('Invalid input. Please enter marks from 0 to 100.')
    else:
        # Call the function and store the result
        final_fee = calculate_fee(course_input, marks_input)
        
        if final_fee is not None:
            print(f"The total fee for {course_input.upper()} is: {final_fee}")

except ValueError:
    print('Invalid input. Marks must be a number.')   





































  

    

   
