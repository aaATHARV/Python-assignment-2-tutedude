
#assingment 2.1
def even_odd(number):
    if number % 2 == 0:
        print(f"The {number } number is Even")
    else:
        print(f"The {number } number is Odd")
number = int(input("enter the number: "))
even_odd(number)



#assingment 2.2
sum = 0
for i in range(51):
    print(i)
    sum += i
print(sum)
print(f"the sum fo integers from 1 to 50 is: {sum}")
print("the sum fo integers from 1 to 50 is:", sum)