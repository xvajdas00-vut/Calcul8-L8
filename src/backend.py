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
        return int(value, self.base)

    def convert_to_base(self, value):
        if self.base == 2:
            return f"{value:b}"  # binárna reprezentácia 
        elif self.base == 8:
            return f"{value:o}"  # oktálna reprezentácia 
        else:
            return str(value)  # desiatková reprezentácia

    def parse_and_evaluate(self, expr):
        expression = expr.replace('÷', '/').replace('×', '*').replace('−', '-')
        

        parts = re.split(r'(\+|\-|\*|\/|%|\^|√|log|sin|cos|!)', expression)
        parts = [p.strip() for p in parts if p.strip()]  
        
        weight = {'^': 4, '*': 3, '/': 3, '%': 3, '+': 2, '-': 2}
        right_assoc = {'^'}
        output = []
        ops = []

        for t in parts:
            if '.' in t:  # Ak ide o desatinné číslo
                val = float(t)
                output.append(val)
            elif t.isdigit():  #ak je celé číslo 
                output.append(self.convert_from_base(t))
            elif t in ('sin', 'cos', '!',):  #Ak ide o tieto funckie 
                output.append(t)
            elif t == '√':  # Ak ide o odmocninu
                output.append(t)
            elif t in weight:  # Ak ide o operátor
                while ops and ops[-1] in weight:
                    top = ops[-1]
                    if ((t not in right_assoc and weight[top] >= weight[t]) or
                        (t in right_assoc and weight[top] > weight[t])):
                        output.append(ops.pop())
                        continue
                    break
                ops.append(t)

        while ops: 
            output.append(ops.pop())

        stack = []
        for t in output:
            if isinstance(t, (int,float)):  
                stack.append(t)
            elif t in weight: 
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
            elif t == '√':
                x = stack.pop()
                stack.append(x**0.5)
            elif t == 'sin':  
                x = stack.pop()
                stack.append(lib.sinus(math.radians(x))) 
            elif t == 'cos':  
                x = stack.pop()
                stack.append(lib.cosinus(math.radians(x))) 
            elif t == '!':  
                x = stack.pop()
                stack.append(lib.factorial(x))

       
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
    return lib.square_root(variance)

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
