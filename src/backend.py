##
# @file backend.py
# @brief Backend logic for the Calcul8-L8 calculator.
#
import lib  # Our lib library
import sys
import re
import math

##
# @brief Backend calculator handling parsing and evaluation.
#
class CalculatorBackend:
    ##
    # @brief Initialize backend with default Decimal mode.
    #
    def __init__(self):
        self.set_mode('Decimal')


    ##
    # @brief Set calculation mode to Decimal, Binary, or Octal.
    # @param mode Mode name ('Decimal', 'Binary', 'Octal').
    #
    def set_mode(self, mode):
        self.mode = mode
        if mode == "Binary":
            self.base = 2
            self.allowed_chars = '01+−^×÷!=C''ANS'
        elif mode == "Octal":
            self.base = 8
            self.allowed_chars = '01234567+−×÷^!=C''ANS'
        else:  # Decimal
            self.base = 10
            self.allowed_chars = '0123456789'


    ##
    # @brief Convert a string from the current base to an integer.
    # @param value String representation in current base.
    # @return Integer value.
    #
    def convert_from_base(self, value):
        try:
            return int(value, self.base)
        except ValueError:
            raise ValueError(f"Invalid number '{value}' for base {self.base}")


    ##
    # @brief Convert an integer to a string in the current base.
    # @param value Integer to convert.
    # @return String representation in current base.
    #
    def convert_to_base(self, value):
        # Integer case
        if self.base == 2:
            return f"{value:b}"  # Binary reprezantation
        elif self.base == 8:
            return f"{value:o}"  # Octal reprezentation
        else:
            # Fallback for other numeric types
            return str(value)

    ##
    # @brief Parse expression into Reverse Polish Notation (RPN) tokens.
    # @param expr Raw expression string.
    # @return List of tokens in RPN order.
    #
    def parse(self, expr):
        # Replace GUI symbols with standard operators
        expression = expr.replace('÷', '/').replace('×', '*').replace('−', '-')
        
        # Preprocess to handle sin0, cos0, tan0 -> sin 0, cos 0, tan 0
        expression = re.sub(r'(sin|cos|tan)(\d+\.?\d*)', r'\1 \2', expression)
        
        # Tokenize the expression, preserving negative numbers and nth roots
        tokens = []
        i = 0
        while i < len(expression):
            c = expression[i]
            if c.isspace():
                i += 1
                continue
            if c.isdigit() or (c == '-' and (i == 0 or expression[i-1] in '(+*/%^√')):
                start = i
                i += 1
                while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    i += 1
                num_str = expression[start:i]
                # convert from base if integer, else parse float in base 10
                if '.' in num_str:
                    num = float(num_str)
                else:
                    num = float(self.convert_from_base(num_str))
                tokens.append(num)
                continue
             # Constants π and e
            if c == 'π':
                tokens.append(lib.pi_fun())
                i += 1
                continue
            if c == 'e':
                tokens.append(lib.e_fun())
                i += 1
                continue
            # Functions sin, cos, tan, log
            if expression.startswith(('sin', 'cos', 'tan', 'log'), i):
                func = 'log' if expression.startswith('log', i) else expression[i:i+3]
                tokens.append(func)
                i += 3
                continue
            # Operators
            if c in '+-*/%^!√':
                tokens.append(c)
                i += 1
                continue
            raise ValueError(f"Invalid character: {c}")

        # Define precedence and associativity
        weight = {'^': 4, '*': 3, '/': 3, '%': 3, '+': 2, '-': 2, 'sin': 5, 'cos': 5, 'tan': 5, '!': 5, '√': 5,'log':5 , 'π': 6,'e':6}
        right_assoc = {'^', 'sin', 'cos', 'tan', '!','log'}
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
        return output

    ##
    # @brief Evaluate RPN tokens to a numeric result.
    # @param output List of RPN tokens.
    # @return Numerical result (float or int).
    #
    def evaluate(self, output):
        stack = []
        for t in output:
            if isinstance(t, float):
                stack.append(t)
            elif isinstance(t, tuple) and t[0] == '√':
                if not stack:
                    raise ValueError("Missing value for root")
                a = stack.pop()
                n = t[1]
                stack.append(lib.nth_root(a,n))
            elif t in {'+', '-', '*', '/', '%', '^','log'}:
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
                elif t == 'log':
                    res = lib.log(a, b)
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
        
        return stack[0]

    ##
    # @brief Parse expression and return evaluated result in current base.
    # @param expr Raw input string.
    # @return Result string in selected base.
    #
    def parse_and_evaluate(self, expr):
        output = self.parse(expr)
        result = self.evaluate(output)
        # format result into selected base
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        if isinstance(result, float) and self.base != 10:
            result = int(result)
        
        return self.convert_to_base(result)
