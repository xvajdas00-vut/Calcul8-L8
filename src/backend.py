import lib  # Our lib library
import sys
import re
import math

class CalculatorBackend:
    def __init__(self):
        self.set_mode('Decimal')

    def set_mode(self, mode):
        self.mode = mode
        if mode == "Binary":
            self.base = 2
            self.allowed_chars = '01'
        elif mode == "Octal":
            self.base = 8
            self.allowed_chars = '01234567'
        else:  # Decimal
            self.base = 10
            self.allowed_chars = '0123456789'

    def convert_from_base(self, value):
        try:
            return int(value, self.base)
        except ValueError:
            raise ValueError(f"Invalid number '{value}' for base {self.base}")

    def convert_to_base(self, value):
        if self.base == 2:
            return f"{value:b}"  # binárna reprezentácia
        elif self.base == 8:
            return f"{value:o}"  # oktálna reprezentácia
        else:
            return str(value)  # desiatková reprezentácia

    def parse_and_evaluate(self, expr):
        # Replace GUI symbols with standard operators
        expression = expr.replace('÷', '/').replace('×', '*').replace('−', '-')
        
        # Preprocess to handle sin0, cos0, tan0 -> sin 0, cos 0, tan 0
        expression = re.sub(r'(sin|cos|tan)(\d+\.?\d*)', r'\1 \2', expression)
        
        # Tokenize the expression, preserving negative numbers and nth roots
        tokens = []
        i = 0
        while i < len(expression):
            char = expression[i]
            if char.isspace():
                i += 1
                continue
            if char.isdigit() or (char == '-' and (i == 0 or expression[i-1] in '(+*/%^√' or expression[i-1:i+1] in ['sin', 'cos', 'tan'])):
                # Handle numbers, including negative numbers
                start = i
                if char == '-':
                    i += 1
                while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    i += 1
                num_str = expression[start:i]
                if num_str == '-' or num_str == '':
                    tokens.append(char)  # Operator, not number
                else:
                    try:
                        tokens.append(float(num_str))
                    except ValueError:
                        raise ValueError(f"Invalid number: {num_str}")
                continue
            if char in '+-*/%^!':
                tokens.append(char)
                i += 1
                continue
            if char == '√':
                tokens.append('√')
                i += 1
                continue
            if expression[i:i+3] in ['sin', 'cos', 'tan']:
                tokens.append(expression[i:i+3])
                i += 3
                continue
            raise ValueError(f"Invalid character: {char}")
            i += 1

        # Shunting Yard algorithm for RPN
        weight = {'^': 4, '*': 3, '/': 3, '%': 3, '+': 2, '-': 2, 'sin': 5, 'cos': 5, 'tan': 5, '!': 5, '√': 5}
        right_assoc = {'^', 'sin', 'cos', 'tan', '!'}
        output = []  # RPN queue
        ops = []     # Operator stack

        i = 0
        while i < len(tokens):
            t = tokens[i]
            if isinstance(t, (int, float)):
                output.append(t)
                i += 1
            elif t == '√':
                # Determine the root index
                if i == 0 or not isinstance(tokens[i-1], (int, float)):
                    n = 2  # Default to square root
                else:
                    if not output:
                        raise ValueError("No index available for nth root")
                    n = output[-1]  # Get the last number as index
                    if n <= 0:
                        raise ValueError("Root index must be a positive number")
                    output.pop()  # Remove the index from output
                # Handle operator precedence
                while (ops and (ops[-1][0] if isinstance(ops[-1], tuple) else ops[-1]) in weight and
                       weight[ops[-1][0] if isinstance(ops[-1], tuple) else ops[-1]] >= weight['√']):
                    output.append(ops.pop())
                ops.append(('√', n))  # Store √ with its index
                i += 1
            elif t in weight:
                while (ops and (ops[-1][0] if isinstance(ops[-1], tuple) else ops[-1]) in weight and
                       ((t not in right_assoc and weight[ops[-1][0] if isinstance(ops[-1], tuple) else ops[-1]] >= weight[t]) or
                        (t in right_assoc and weight[ops[-1][0] if isinstance(ops[-1], tuple) else ops[-1]] > weight[t]))):
                    output.append(ops.pop())
                ops.append(t)
                i += 1
            else:
                raise ValueError(f"Invalid token: {t}")

        while ops:
            output.append(ops.pop())

        # Evaluate RPN expression
        stack = []
        for t in output:
            if isinstance(t, (int, float)):
                stack.append(t)
            elif t in {'+', '-', '*', '/', '%', '^'}:
                if len(stack) < 2:
                    raise ValueError("Insufficient operands for binary operator")
                b, a = stack.pop(), stack.pop()
                if t == '+':
                    res = lib.add(a, b)
                elif t == '-':
                    res = lib.subtract(a, b)
                elif t == '*':
                    res = lib.multiply(a, b)
                elif t == '/':
                    res = lib.divide(a, b)
                elif t == '%':
                    res = lib.modulo(a, b)
                elif t == '^':
                    res = lib.exponentiation(a, b)
                stack.append(res)
            elif isinstance(t, tuple) and t[0] == '√':
                if not stack:
                    raise ValueError("No operand for nth root")
                a = stack.pop()
                n = t[1]
                stack.append(lib.nth_root(a, n))
            elif t == 'sin':
                if not stack:
                    raise ValueError("No operand for sin")
                x = stack.pop()
                stack.append(lib.sinus(math.radians(x)))
            elif t == 'cos':
                if not stack:
                    raise ValueError("No operand for cos")
                x = stack.pop()
                stack.append(lib.cosinus(math.radians(x)))
            elif t == 'tan':
                if not stack:
                    raise ValueError("No operand for tan")
                x = stack.pop()
                stack.append(lib.tangens(math.radians(x)))
            elif t == '!':
                if not stack:
                    raise ValueError("No operand for factorial")
                x = stack.pop()
                stack.append(lib.factorial(x))

        if not stack:
            raise ValueError("Empty expression")
        if len(stack) > 1:
            raise ValueError("Incomplete evaluation: too many operands")
        
        result = stack[0]
        return self.convert_to_base(result)
        
def calculate_stddev(numbers):
    n = len(numbers)
    if n < 2:
        raise ValueError(
            "Pro výpočet směrodatné odchylky jsou potřeba alespoň dvě čísla."
        )
    mean = sum(numbers) / n
    variance = sum((x - mean) ** 2 for x in numbers) / (n - 1)
    return lib.nth_root(variance, 2)

def main():
    try:
        # Čtení dat ze standardního vstupu
        data = sys.stdin.read()
        numbers = list(map(float, data.split()))
        result = calculate_stddev(numbers)
        print(result)
    except Exception as e:
        print(f"Chyba: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()