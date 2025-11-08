name=input("Enter your name:")
print("Hello ,"+name+"!")
age=int(input("Enter your age:"))
print("you will be",age+1,"year old next year.")
price=float(input("Enter the price:"))
discount=price*0.1
print("discount is:",discount)
answer=input("Are you student? Yes or No:")
is_student=answer=="Yes"
if is_student:
    print("welcome student")
else:
    print("hello guest")