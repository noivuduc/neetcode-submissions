class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        def add(a, b):
            return a + b
        def subtract(a, b):
            return a - b
        def multiply(a, b):
            return a * b
        def divide(a, b):
            return int(a / b)
        operators = {
            "+": add,
            "-": subtract,
            "*": multiply,
            "/": divide
        }

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                b = stack.pop()
                a = stack.pop()
                res = operators[token](a, b)
                stack.append(res)
        return stack[-1]