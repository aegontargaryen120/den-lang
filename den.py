#!/opt/homebrew/bin/python3.15

import sys

iota_counter = 0
def iota(reset=False):
    global iota_counter
    if reset:
        iota_counter = 0
    result = iota_counter
    iota_counter += 1
    return result


OP_PUSH=iota(True)
OP_POP=iota()
OP_PLUS=iota()
OP_MINUS=iota()
OP_MULT=iota()
OP_DIV=iota()
OP_STRING=iota()
OP_DUMP=iota()

def parse(tokens):
    ir = []
    for token in tokens:
        if token.isdigit():
            ir.append((OP_PUSH, int(token)))
            
        elif token.count('.') == 1 and token.replace('.', '', 1).isdigit():
            ir.append((OP_PUSH, float(token)))
            
        elif token == '+':
            ir.append((OP_PLUS, ))

        elif token == '-':
            ir.append((OP_MINUS, ))

        elif token == '*':
            ir.append((OP_MULT, ))

        elif token == '/':
            ir.append((OP_DIV, ))

        elif token == "pop":
            ir.append((OP_POP, ))

        elif token == '.':
            ir.append((OP_DUMP, ))

        elif len(token) > 1:
            ir.append((OP_STRING, token))

        else:
            raise SyntaxError(f"Unknown token: '{token}'")
    return ir


def _interpret(ir):
    stack = []
    for inst in ir:
        if inst[0] == OP_PUSH:
            stack.append(inst[1])
            
        elif inst[0] == OP_PLUS:
            if len(stack) < 2:
                raise IndexError("Too few elements on stack for OP_PLUS.")
            b = stack.pop()
            a = stack.pop()
            stack.append(a + b)
            
        elif inst[0] == OP_DUMP:
            if len(stack) < 1:
                raise IndexError("OP_DUMP expects one element on stack.")
            print(stack.pop())

        elif inst[0] == OP_MINUS:
            if len(stack) < 2:
                raise IndexError("Too few elements on stack for OP_PLUS.")
            b = stack.pop()
            a = stack.pop()
            stack.append(a - b)

        elif inst[0] == OP_MULT:
            if len(stack) < 2:
                raise IndexError("Too few elements on stack for OP_PLUS.")
            b = stack.pop()
            a = stack.pop()
            stack.append(a * b)

        elif inst[0] == OP_DIV:
            if len(stack) < 2:
                raise IndexError("Too few elements on stack for OP_PLUS.")
            b = stack.pop()
            a = stack.pop()
            if b == 0:
                raise ZeroDivisionError("Division by zero")
            stack.append(a / b)

        elif inst[0] == OP_POP:
            if len(stack) < 1:
                raise IndexError("OP_POP expected at least one operand on stack.")
            stack.pop()

        elif inst[0] == OP_STRING:
            stack.append(inst[1])

        else:
            raise SyntaxError("Unknown IR instruction.")


def usage(programName, errorType, errFile=None):
    print(f"Usage: {programName} <input_file>")
    if errorType == "!arg":
        print(f"ERROR: Argument not provided: <{errFile}>")
    elif errorType == ">arg":
        print(f"ERROR: Additional arguments")
    elif errorType == "!read":
        print(f"ERROR: Could not read file: '{errFile}'")
    else:
        print("Unsupported argument type")
        sys.exit(1)


def lex(source):
    tokens = []
    i = 0
    if source.strip() != "":
        while i < len(source):
            char = source[i]
            if char == '+':
                tokens.append(char)
                i += 1
            
            elif char == '-':
                tokens.append(char)
                i += 1
            
            elif char == '.':
                tokens.append(char)
                i += 1
            
            elif char == '"':
                i += 1
                string = ""

                while i < len(source) and source[i] != '"':
                    string += source[i]
                    i += 1

                if i >= len(source):
                    raise SyntaxError("Unterminated string literal.")

                tokens.append(string)
                i += 1
                
            elif char.isdigit():
                number = ""

                while i < len(source) and (source[i].isdigit() or (source[i] == '.' and source[i+1].isdigit())):
                    number += source[i]
                    i += 1
                
                tokens.append(number)
                i += 1

            elif char.isspace():
                i += 1

            elif char == '*':
                tokens.append(char)
                i += 1

            elif char == '/':
                tokens.append(char)
                i += 1

            else:
                ident = ""
                
                while i < len(source) and source[i].isalpha():
                    ident += source[i]
                    i += 1
                        
                tokens.append(ident)

    else:
        raise SyntaxError("Empty source string")
    return tokens


if len(sys.argv) < 2:
    usage(sys.argv[0], "!arg", "input_file")
    sys.exit(1)
elif len(sys.argv) > 2:
    usage(sys.argv[0], ">arg")
    sys.exit(1)

try:
    with open(sys.argv[1], "r") as infile:
        tokens = lex(infile.read())
        ir = parse(tokens)
        _interpret(ir)
except FileNotFoundError:
    usage(sys.argv[0], "!read", sys.argv[1])
