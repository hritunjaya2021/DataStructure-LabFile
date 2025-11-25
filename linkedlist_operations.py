class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            print("Added to list:", value)
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node
        print("Added to list:", value)

    def delete(self, value):
        if self.head is None:
            print("Cannot delete from empty list")
            return

        if self.head.data == value:
            print("Removed from list:", value)
            self.head = self.head.next
            return

        current = self.head
        while current.next is not None:
            if current.next.data == value:
                print("Removed from list:", value)
                current.next = current.next.next
                return
            current = current.next

        print("Element not present:", value)

    def search(self, value):
        current = self.head
        while current is not None:
            if current.data == value:
                print("Element located:", value)
                return
            current = current.next
        print("Element not located:", value)

    def display(self):
        if self.head is None:
            print("The list contains no elements")
            return

        print("List contents: ", end="")
        current = self.head
        while current is not None:
            print(current.data, end=" -> ")
            current = current.next
        print("END")

# Demonstration
my_list = SinglyLinkedList()

my_list.insert(10)
my_list.insert(20)
my_list.insert(30)

my_list.display()

my_list.search(20)
my_list.delete(20)

my_list.display()

my_list.search(50)