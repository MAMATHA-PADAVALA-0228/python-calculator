

history=[]


def Calculate(num1,num2,choice):
    if(choice==1):
        print("Addition")
        history.append(f'{num1} + {num2} = {num1+num2}')
        print(f'{num1} + {num2} = {num1+num2}')
    elif(choice==2):
        print("Subtraction")
        history.append(f'{num1} - {num2} = {num1-num2}')
        print(f'{num1} - {num2} = {num1 - num2}')
    elif(choice==3):
        print("Multiplication")
        history.append(f'{num1} * {num2} = {num1*num2}')
        print(f'{num1} * {num2} = {num1*num2}')
    elif(choice==4):
        print("Division")
        if(num2==0):
            print("Can't divide by 0")
            return
        history.append(f'{num1} / {num2} = {num1/num2}')
        print(f'{num1} / {num2} = {num1/num2}')
    else:
        print("Invalid choice")


def displayHistory():
    if(len(history)==0):
        print("No History Available")
    else:
        print('------History------')
        for i in range(len(history)):
            print(str(i+1)+'. '+str(history[i]))
        print('--------------------')

def cleanHistory():
    if(len(history)==0):
        print("No History Available")
    else:
        history.clear()
        print("History Cleared Successfully")


def Calculator():
    while(True):
        print("-------------------------Menu-----------------------------")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. View History")
        print("6. Clean History")
        print("7. Exit")
        try:
            choice=int(input("Enter your choice: "))
            if(choice==5):
                displayHistory()
            elif(choice==6):
                cleanHistory()
            elif(choice==7):
                print("Exiting....................")
                break
            else:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
                Calculate(num1, num2, choice)
        except ValueError:
            print("Invalid input! Please enter a valid number.")
            continue



Calculator()