def check_balanced_parentheses(expression):
    stack = []
    bracket_pairs = {')': '(', '}': '{', ']': '['}
    
    for char in expression:
        if char in '({[':
            stack.append(char)
        elif char in ')}]':
            if not stack or stack[-1] != bracket_pairs[char]:
                return False
            stack.pop()
    
    return len(stack) == 0

# Test cases
test_expressions = [
    "(a + b) * (c - d)",
    "{[()]}",
    "({[}])",
    "((()))",
    "[(])",
    "{[]}(())",
    "((("
]

print("Expression Balance Status:")
print("--------------------------")

for expr in test_expressions:
    if check_balanced_parentheses(expr):
        print(f"'{expr}' - Properly balanced")
    else:
        print(f"'{expr}' - Not properly balanced")