greeting = "Hello"
name = "Bob"



def greet():
    global greeting
    greeting = "Goodbye"
    name = "Alice"
    message = F"{greeting}n{name}!"
    print(message)
    
    
greet()


print(greeting)


print(name)