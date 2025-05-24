# project3.py
#
# ICS 33 Spring 2025
# Project 3: Why Not Smile?
#
# The main module that executes your Grin interpreter.
#
# WHAT YOU NEED TO DO: You'll need to implement the outermost shell of your
# program here, but consider how you can keep this part as simple as possible,
# offloading as much of the complexity as you can into additional modules in
# the 'grin' package, isolated in a way that allows you to unit test them.
from grin import GrinParseError
from grin.parsing import parse, GrinParseError
import run_program
def read():
    overall = []
    while True:
        try:
            inp = input().strip()
            if inp == ".":
                break
            if inp:
                overall.append(inp)
        except EOFError:
            break
    return overall

def main() -> None:
    try:
        program = read()
        overall = list(parse(program))
        run_program.execute(overall)
    except GrinParseError as e:
        print(e)


if __name__ == '__main__':
    main()
