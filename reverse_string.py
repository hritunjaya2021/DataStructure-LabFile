class Stack:
    def __init__(self):
        self.stack = []

    def push(self, char):
        self.stack.append(char)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        return None

    def is_empty(self):
        return len(self.stack) == 0

def reverse_string(input_string):
    s = Stack()

    for ch in input_string:
        s.push(ch)

    reversed_string = ""
    while not s.is_empty():
        reversed_string += s.pop()

    return reversed_string

text = "PYTHON PROGRAM"
print("Input text:", text)
print("Reversed result:", reverse_string(text))