back_stack = []
forward_stack = []

def visit_page(url):
    back_stack.append(url)
    forward_stack.clear()
    print(f"Visited: {url}")

def go_back():
    if len(back_stack) <= 1:
        print("Cannot go back further")
        return
    
    current_page = back_stack.pop()
    forward_stack.append(current_page)
    previous_page = back_stack[-1]
    print(f"Back to: {previous_page}")

def go_forward():
    if not forward_stack:
        print("Cannot go forward further")
        return
    
    next_page = forward_stack.pop()
    back_stack.append(next_page)
    print(f"Forward to: {next_page}")

def show_history():
    if not back_stack:
        print("No browsing history")
    else:
        print("Browsing History:", " -> ".join(back_stack))

while True:
    print("\nBrowser Navigation Menu")
    print("1. Visit New Page")
    print("2. Go Back")
    print("3. Go Forward")
    print("4. Show History")
    print("5. Exit")

    choice = input("Select option: ")
    
    if choice == "1":
        page = input("Enter website URL: ")
        visit_page(page)
    elif choice == "2":
        go_back()
    elif choice == "3":
        go_forward()
    elif choice == "4":
        show_history()
    elif choice == "5":
        print("Closing browser")
        break
    else:
        print("Invalid selection")