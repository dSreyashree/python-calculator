# Simple CLI Calculator
import sys

HISTORY = []

def add(a, b): 
    return a + b
def sub(a, b): 
    return a - b
def mul(a, b): 
    return a * b
def div(a, b):
    if b == 0:
        raise ValueError("Division by zero")
    return a / b

ops = {"add": add, "sub": sub, "mul": mul, "div": div}

def repl():
    print("Simple Calculator (type 'help' for commands, 'quit' to exit)")
    while True:
        try:
            line = input("calc : ").strip()
        except (EOFError, KeyboardInterrupt):
            print('\nBye!')
            break
        if not line:
            continue
        if line.lower() in ("quit", "exit"):
            break
        if line.lower() == "help":
            print("Usage: <op> <num1> <num2>")
            print("operations: add sub mul div   | commands: history, clear")
            continue
        if line.lower() == "history":
            for i, h in enumerate(HISTORY, 1):
                print(f"{i}. {h}")
            continue
        if line.lower() == "clear":
            HISTORY.clear()
            print("History cleared.")
            continue
        parts = line.split()
        if len(parts) != 3:
            print("Invalid input. Type 'help' for usage.")
            continue
        op, a_s, b_s = parts
        if op not in ops:
            print("Unknown op. Use: add sub mul div")
            continue
        try:
            a = float(a_s); b = float(b_s)
            res = ops[op](a, b)
            HISTORY.append(f"{op} {a} {b} = {res}")
            print(res)
        except Exception as e:
            print("Error:", e)

if __name__ == '__main__':
    repl()
