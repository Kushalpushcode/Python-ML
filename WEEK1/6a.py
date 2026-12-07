
stack = []

def push():
    value = int(input("Enter value: "))
    stack.append(value)
    print("Element inserted")

def pop():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Deleted element:", stack.pop())

def peek():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Top element:", stack[-1])

def display():
    if len(stack) == 0:
        print("Stack is Empty")
    else:
        print("Stack:", stack)


while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        push()
    elif choice == 2:
        pop()
    elif choice == 3:
        peek()
    elif choice == 4:
        display()
    elif choice == 5:
        break
    else:
        print("Invalid choice")
