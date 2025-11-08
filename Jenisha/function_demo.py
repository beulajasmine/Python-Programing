#basic function
def greet():
    print("Hello World")
greet()
greet()
greet()

#greeting with name
def greet_user(name):
    print("Hello ",name)
greet_user("Ramesh")
greet_user("Raj")
greet_user("Bright")
greet_user("Jeni")

#square function
def square(num):
    return num*num
print("result",square(5))
print(square(10))
print(square(100))

#add function
def add(num1,num2):
    return num1+num2
print("result",add(10,20))
print(add(20,50))
print(add(120,500))

#maximum of two numbers
def get_max(a,b):
    if a>b:
        return a
    else:
        return b
max_value=get_max(40,30)
print("Maximum:",max_value)

#calling function inside a loop
def greet_user(name):
    print("Hello, ",name,"!")
names=["Raj","Bright","Jeni"]
for name in names:
    greet_user(name)

#function with default values
def greet_default(name="Guest"):
    print("Hello,",name)
greet_default()
greet_default("Raj")