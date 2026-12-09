# 1. Variables and Data Types
greeting = "Welcome"
minimum_age = 18

# 2. Functions
def check_access(user_name, user_age):
    # 3. Conditional Logic (if/else)
    if user_age >= minimum_age:
        return f"{greeting}, {user_name}! You have access."
    else:
        return f"Sorry, {user_name}. You must be at least {minimum_age}."

# 4. User Input and Type Conversion
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Calling the function and printing the result
message = check_access(name, age)
print(message)

# 5. Loops and Lists
items = ["Python", "Variables", "Loops"]
print("\nTopics covered:")
for item in items:
    print(f"- {item}")
