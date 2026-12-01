**QUESTION 1**: Why Python variable is best described as a label that points to an object in memory rather than a fixed container that holds a value.
Answer is as follows:

Variable in Python is used to store, access, modify values. However, a variable does not act as a fixed container that holds a value,Insted it works as a label or name that refers to an object stored in memory.
Bottle Analogy:
Think of it like a bottle with water inside it. The bottle represents the object, the water represents the value and the label on the bottle represents the variable name. Lbel helps us to identify the bottle. Similarly, a variable name helps us to identify and access an object in python.
In Python everthing is object that has some facts and actions associated with it. For eg: X= 10 here x is the variable name or lable, that refers to the object(10) in the memory, X doesn't phsically stores 10 inside itself , X acts as a refernce to an object (10) in the memory.
Python also allows to assign different values to same variable. for eg: 
x=10
x=20
print(x)
Output: 20
initially x refers to the integer object 10, after reassignment , it refers to the integer object 20.Pyhton variable updates its refernce , so variable is not a fixed container that hold a value, it acts as a refernce.


**OUESTION 2**: Given the following code, write the exact output that will be printed, code is:
x=5
print(5)
x="hello"
print(x)
x= x+ "world"
print(x)
Answer is as follows:

Output is :
5
hello
hello world 

Explanation:
Pyhton is an interpreted language, it executed the code line by line. Firstly the Variable x refers to the object 5, so 5 is printed then after reassigning,it refers to string object which is hello , so hello printed. In the next line concatenation is used,output is hello world.

**QUESTION 4**:Discuss the trade-offs of repeatedly reassigning a single variable versus using a collection to keep all values.In Python, a variable can refer to different data types at different times. We can either repeatedly reassign a single variable or use a collection to keep multiple values together.

Answer is as follows: 

1. Reassigning a Single Variable

Reassignment means giving a new value to an existing variable.

For eg:
data = 10
data = "Hello"
data = [1, 2, 3]

Here, the variable data refers to an integer, then a string, and finally a list.

Advantages:
- It is simple and easy to write.
- It requires fewer variable names.
- It is useful when the previous value is no longer needed.

Disadvantages:
- It can make code confusing.
- Previous values are no longer accessible through that variable.
- It can make debugging difficult.

2. Using a Collection

A collection is used to keep multiple values together in one variable. Lists and dictionaries are examples of collections.

For example, a list can store multiple values together:

data = [10, "Hello", 20]

Here, all three values are kept together instead of replacing the previous value.

Advantages:
- It keeps multiple values organized.
- It makes code easier to understand.
- It helps in managing and accessing values.

Disadvantages:
- It requires some additional memory.
- It may be unnecessary when only one value is needed.

 3. Code Readability

Repeatedly assigning unrelated values to the same variable can make the code confusing because its purpose keeps changing.

Using a collection keeps multiple values organized and makes the code easier to understand.

 4. Debugging

Debugging means finding and correcting errors in a program.

Repeated reassignment can make debugging difficult because previous values are replaced and it becomes harder to track the data.

Collections make it easier to keep track of multiple values together.

 5. Memory Usage

Repeatedly reassigning a variable changes the object it refers to. The previous object may be removed from memory when it is no longer needed.

Collections require some additional memory to organize and store multiple values.

**OUESTION 5: The following code attempts to read a city name and display it but nothing appears as output, explain why, code:
city= input("enter city:") 
 
 Answers is as follows: 
 input() fucntion is used to accept information from the user, it can't displays the information.
 To display the information print() function must be used.
 corrected code is:
 city= input("enter city:") 
 print(city)




