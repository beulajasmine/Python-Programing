#lower
original ="Hello World"
Lowered=original.lower()
print("Lowered:",Lowered)

#upper method
uppered=original.upper()
print("uppered:",uppered)

#strip() method
nessy="python"
cleaned=nessy.strip()
print("After strip:",cleaned)

#replace() method
text="Java is powerful"
updated=text.replace("Java","Python")
print("After replace:",updated)

#split() method
sentence="Python is easy to learn"
words=sentence.split()
print(" Split result:",words)

#find() method
text="Learn Python is fun"
position=text.find("Python")
print("Fount at index:",position)

#title4() method
heading="Welcome to python programming"
formatted=heading.title()
print("Title case:",formatted)

#capitalize() method
msg="hello WORLD"
cleaned=msg.capitalize()
print("capitalize:",cleaned)

#startswith() method
greeting="Hello everyone"
print(greeting.startswith("Hello"))
print(greeting.startswith("Hi"))

#endswith() method
print(greeting.endswith("everyone"))
print(greeting.endswith("Hello"))

#count() method
sentence="Python is easy. python is powerful. python is popular."
count=sentence.count("python")
print("total Count:",count)

#isalpha() method
name="python"
print(name.isalpha())
mixed="Python3"
print(mixed.isalpha())

#isdigit() method
num="2025"
print(num.isdigit())
bad_input="year2025"
print(bad_input.isdigit())

#isalnum() method
code="abc123"
print(code.isalnum())
value="abc 123"
print(value.isalnum())

#Join() method
words=["python","is","awesome"]
result="".join(words)
print(result)