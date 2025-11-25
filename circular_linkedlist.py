class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class CircularSinglyLinkedList:
    def __init__(self):
        self.last = None

    def insert_at_beginning(self, value):
        new_node = Node(value)

        if self.last is None:
            self.last = new_node
            new_node.next = new_node
            print("First node added at start:", value)
            return

        new_node.next = self.last.next
        self.last.next = new_node
        print("Node added at start:", value)

    def insert_at_end(self, value):
        new_node = Node(value)

        if self.last is None:
            self.last = new_node
            new_node.next = new_node
            print("First node added at end:", value)
            return

        new_node.next = self.last.next
        self.last.next = new_node
        self.last = new_node
        print("Node added at end:", value)

    def insert_after(self, target, value):
        if self.last is None:
            print("Cannot insert - list is empty")
            return

        current = self.last.next

        while True:
            if current.data == target:
                new_node = Node(value)
                new_node.next = current.next
                current.next = new_node

                if current == self.last:
                    self.last = new_node

                print(f"Added {value} after {target}")
                return

            current = current.next
            if current == self.last.next:
                break

        print(f"Cannot insert - target {target} not found")

    def delete_beginning(self):
        if self.last is None:
            print("Cannot delete - list is empty")
            return

        first = self.last.next

        if self.last == first and first.next == first:
            print("Removed only node:", first.data)
            self.last = None
            return

        print("Removed from start:", first.data)
        self.last.next = first.next

    def delete_end(self):
        if self.last is None:
            print("Cannot delete - list is empty")
            return

        first = self.last.next

        if self.last == first and first.next == first:
            print("Removed only node:", self.last.data)
            self.last = None
            return

        current = first
        while current.next != self.last:
            current = current.next

        print("Removed from end:", self.last.data)
        current.next = self.last.next
        self.last = current

    def search(self, value):
        if self.last is None:
            print("Cannot search - list is empty")
            return

        current = self.last.next
        while True:
            if current.data == value:
                print("Located in list:", value)
                return
            current = current.next
            if current == self.last.next:
                break
        print("Not located in list:", value)

    def display(self):
        if self.last is None:
            print("List contains no elements")
            return
            
        print("Circular List: ", end="")
        current = self.last.next
        while True:
            print(current.data, end=" -> ")
            current = current.next
            if current == self.last.next:
                break
        print("(loop)")

# Demonstration
cll = CircularSinglyLinkedList()

cll.insert_at_end(10)
cll.insert_at_end(20)
cll.insert_at_end(40)
cll.insert_at_beginning(5)
cll.insert_after(20, 30)

cll.display()

cll.search(30)
cll.search(100)

cll.delete_beginning()
cll.display()

cll.delete_end()
cll.display()