# lab1.py

# Starter code for lab 1 in ICS 32 Programming with Software Libraries in Python

# Replace the following placeholders with your information.
# Please see the README in this repository for the requirements of this lab exercise

# Candido Armando Colin Mejia
# ccolinme@uci.edu
# 56964382
def calculator(left_side, right_side, operator):
    if operator == '+':
        answer = left_side + right_side
    elif operator == '-':
        answer = left_side - right_side
    elif operator == '*':
        answer = left_side * right_side
    elif operator == '/':
        if right_side == 0:
            return "is not possible, error, try again"
        answer = left_side / right_side
    else:
        return "you entered a something wrong"
    return answer

def main():
    print("Welcome to ICS 32 PyCalc!")
    
    while True:
        left_side = int(input("Enter the left operand: "))
        right_side = int(input("Enter the right operand: "))
        operator = input("Enter your desired operator (+, -, or *):")
        print("The result of your calculation is:",calculator(left_side, right_side, operator))

        if input("Run another calculation (y/n)?") != 'y':
            print("thank you")
            break
if __name__ == "__main__":
    main()
