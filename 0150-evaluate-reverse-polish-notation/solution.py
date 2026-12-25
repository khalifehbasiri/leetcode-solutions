class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        ops = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": lambda x, y: int(x / y)
        }
        stack = []

        for token in tokens:
            if token in ops:
                x = stack.pop()
                y = stack.pop()
                stack.append(ops[token](y, x))
            else:
                stack.append(int(token))
        
        return stack[-1]