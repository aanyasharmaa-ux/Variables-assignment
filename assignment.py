# que3: Write a Python function named greet_city() that:
# Prompts the user with input("Enter city name: ")
# Stores the entered string variable called city_name
# Strips any leading/ trailing whitespaces
#Prints the message "welcome to <city_name>!"
#your solution must handle the case where the user enters only spaces (print"No City entered.")



def greet_city():
  city_name=input("Enter City name: ")
  city_name=city_name.strip()
  if city_name == "":
    print("No City entered.")
  else:
    
    print(f"welcome to {city_name}!")
    

greet_city()

# Question 5: Correct Code
City= input("Enter city: ")
print (City)