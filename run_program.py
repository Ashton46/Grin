from project3 import read
from command import implement_let
from grin.token import GrinTokenKind
from handling_var import labels, implement_print, implement_gosub, implement_goto, implement_innum, implement_instr, implement_return
from arithmetic import implement_condition, implement_math


class Run:
    def __init__(self, program):
        self.var = {}
        self.labels = {}
        self.line = 0
        self.points = []
        self.program = []
        for tokens in program:
            if (len(tokens) >= 2 and
                    tokens[0].kind() == GrinTokenKind.IDENTIFIER and
                    tokens[1].kind() == GrinTokenKind.COLON):
                self.labels[tokens[0].text().upper()] = len(self.program)
                if len(tokens) > 2:
                    self.program.append(tokens[2:])
            else:
                self.program.append(tokens)

def execute(overall):
    state = Run(overall)
    while 0 <= state.line < len(state.program):
        n = state.program[state.line]
        if not n:
            state.line += 1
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
                if len(n) >= 5 and n[2].text().upper() == "IF":
                    left = n[3]
                    op = n[4].text()
                    right = n[5]
                    left_val = state.var.get(left.text(),
                                             0) if left.kind() == GrinTokenKind.IDENTIFIER else left.value()
                    right_val = state.var.get(right.text(),
                                              0) if right.kind() == GrinTokenKind.IDENTIFIER else right.value()
                    condition_met = False
                    if op == "=":
                        condition_met = (left_val == right_val)
                    elif op == "<>":
                        condition_met = (left_val != right_val)
                    elif op == "<":
                        condition_met = (left_val < right_val)
                    elif op == "<=":
                        condition_met = (left_val <= right_val)
                    elif op == ">":
                        condition_met = (left_val > right_val)
                    elif op == ">=":
                        condition_met = (left_val >= right_val)
                    else:
                        raise ValueError(f"Invalid operator {op}")
                    if condition_met:
                        implement_goto([n[0], n[1]], state)
                        continue
                else:
                    implement_goto(n, state)
                    continue
                state.line += 1
            elif a == "GOSUB":
                if implement_condition(n, state, None):
                    state.points.append(state.line + 1)
                    implement_goto(n, state)
                    continue
                else:
                    state.line += 1
            elif a == "RETURN":
                if not state.points:
                    raise ValueError("RETURN without GOSUB")
                implement_return(state)
                continue
            elif a == "INNUM":
                implement_innum(n, state)
            elif a == "INSTR":
                implement_instr(n, state)
            elif a == "END":
                return
            else:
                raise ValueError("Unknown")
            if a not in ["GOTO", "GOSUB", "RETURN", "END"]:
                state.line = state.line + 1
        except Exception as e:
            print(f"Error {e}")
            return

