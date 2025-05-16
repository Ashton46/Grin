from project3 import read
from command import implement_let
from grin.token import GrinTokenKind
from handling_var import labels, implement_print, implement_gosub, implement_goto, implement_innum, implement_instr, implement_return
from arithmetic import implement_condition, implement_math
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
        n = overall[state.line]
        if len(n) > 1 and n[0]:
            if n[0].kind() == GrinTokenKind.IDENTIFIER:
                if n[1].kind() == GrinTokenKind.COLON:
                    n = n[2:]
        if not n:
            state.line = state.line + 1
            continue
        a = n[0].text().upper()
        try:
            if a == "LET":
                implement_let(n, state)
            elif a == "PRINT":
                implement_print(n, state)
            elif (a == "ADD") or (a == "SUB") or (a == "MULT") or (a == "DIV"):
                implement_math(a, n, state)
            elif a == "GOTO":
                result = implement_condition(n, state, implement_goto)
                if result:
                    implement_goto(n, state)
            elif a == "GOSUB":
                result = implement_condition(n, state, implement_gosub)
                if result:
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
                raise ValueError("Unknown")
        except Exception as e:
            print("Error")
            break
        state.line = state.line + 1

