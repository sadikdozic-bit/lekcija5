# Define a global variable "greeting"
greeting = "Hello"


# Define a function "greet" thet takes a "name" parameter
def greet("name"):
    global message
    message = f"{greeting},{name}!"
    print(message)


greet("Bob")  # Hello Bob
print(message) # Output: Hello Bob

message = f"{greeting}, student!"
print(message)