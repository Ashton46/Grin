from project3 import read
from command import parse, implement_let
from handling_var import labels, implement_print, implement_gosub, implement_goto, implement_innum, implement_instr, implement_return
from arithmetic import implement_condition, implement_math, conditions
class Run:
    def __init__(self):
        self.var = {}
        self.labels = {}
        self.line = 0
        self.points = []
def execute(overall):
    state = Run()
    state.labels = labels(overall)
    while (state.line >= 0) and (state.line < len(overall)):
        line = overall[state.line]
        if ":" in line:
            n = line.split(":", 1)
            line = n[1].strip()
        if line == "":
            state.line = state.line + 1
            continue
        n = line.split()
        a = n[0]
        a = a.upper()
        try:
            if a == "LET":
                implement_let(n, state)
            elif a == "PRINT":
                implement_print(n, state)
            elif a == "ADD" or a == "SUB" or a == "MULT" or a == "DIV":
                implement_math(a, n, state)
            elif a == "GOTO":
                do_jump = implement_condition(n, state, implement_goto)
                if do_jump:
                    implement_goto(n, state)
            elif a == "GOSUB":
                do_sub = implement_condition(n, state, implement_gosub)
                if do_sub:
                    implement_gosub(n, state)
            elif a == "RETURN":
                implement_return(state)
            elif a == "INNUM":
                implement_innum(n, state)
            elif a == "INSTR":
                implement_instr(n, state)
            elif a == "END":
                break
            else:
                raise ValueError("Something went wrong!")
        except Exception as e:
            raise RuntimeError(e)

