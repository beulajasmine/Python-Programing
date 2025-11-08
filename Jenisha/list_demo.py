#my_list
my_list=["apple","banana","mango"]
print(my_list)
numbers=[10,20,30,40]
print(numbers)

#mixed data types
mixed=["Hello",99,3.14,True]
print(mixed)

#empty list
empty_list=[]
print(len(empty_list))

#accessing elements from list_indexing
fruits=["apple","banana","mango","cherry"]

#access first item
first_item=fruits[0]
print("first_item:",first_item)
third_item=fruits[2]
print("third_item:",third_item)
last_item=fruits[3]
print("last_item:",last_item)

#access last_item using negative index
last_item_alt=fruits[-1]
print("last item negative index:",last_item_alt)

#updation list items
fruits=["apple","banana","mango","cherry"]
fruits[1]="blueberry"
print(fruits)
fruits[-1]="red"
print(fruits)
fruits[0]="green"
print(fruits)

#adding items to a list
#creat empty list
fruits=[]

#append method
fruits.append("apple")
fruits.append("banana")
fruits.append("mango")
print(fruits)

#rversed method
fruits=["apple","banana","mango","cherry"]
for furits in fruits:
    print(furits)

#insert method
fruits.insert(1,"red")
print(fruits)

#extend method
fruits.extend(["mango","kiwi"])
print(fruits)

#removing items from list
colors=["red","green","blue","yellow","purple"]
print(colors)

#remove by value
colors.remove("purple")
print(colors)

#remove by index-pop
colors.pop(2)
print(colors)
colors.pop()
print(colors)

#clear the list
colors.clear()
print(colors)
countries=["India","China","USA","Japan"]
print(countries)

#for loop
for each_country in countries:
    print("I want to vist" +each_country)
for i  in range(len(countries)):
    print("Country at index"+ str(i) +":"+ countries[i])

#while loop
index=0
while index<len(countries):
    print(countries[index])
    index+=1