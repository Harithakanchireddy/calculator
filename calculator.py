# importing modules
import addition
import subtraction
import multification
import division
import modulusDivision


operations = (
    "1.Addition \n",
    "2.Subtraction \n",
    "3.Multification \n",
    "4.Division \n",
    "5.Modulus Division\n"
)



# main function
if __name__ == "__main__":
    print(*operations)
    choice = int(input("Please select your operation: "))
    if choice == 1:
        a , b = map(int, input("Please enter two valuse with spaces : ").split())
        res = addition.add(a, b)
        print("Sum of two numbers is: ",res)
    elif choice == 2:
        a , b = map(int, input("Please enter two valuse with spaces : ").split())
        res = subtraction.sub(a, b)
        print("Sub of two numbers is: ",res)
    elif choice == 3:
        a , b = map(int, input("Please enter two valuse with spaces : ").split())
        res = multification.mul(a, b)
        print("Mul of two numbers is: ",res)
    elif choice == 4:
        a , b = map(int, input("Please enter two valuse with spaces : ").split())
        res = division.div(a, b)
        print("div of two numbers is: ",res)
    elif choice == 5:
        a , b = map(int, input("Please enter two valuse with spaces : ").split())
        res = modulusDivision.mod(a, b)
        print("modulusdivision of two numbers is: ",res)
    else:
        print("Please select in between 1-5")



