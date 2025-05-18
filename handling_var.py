from grin.token import GrinToken, GrinTokenKind
from grin.parsing import parse, GrinParseError
def implement_print(n, state):
    val = n[1]
    kind = val.kind()
    if kind == GrinTokenKind.LITERAL_STRING:
        print(val.value())
    elif kind == GrinTokenKind.IDENTIFIER:
        var = val.text()
        print(state.var.get(var, 0))
    else:
        print(val.value())
def implement_innum(n, state):
    tok = n[1]
    var = tok.text()
    running = False
    while not running:
        try:
            val = input("? ")
            val = val.strip()
            if "." in val:
                num = float(val)
                state.var[var] = num
            else:
                int_val = int(val)
                state.var[var] = int_val
            running = True
        except ValueError:
            print("Enter a number!!!!")
def implement_instr(n, state):
    tok = n[1]
    var = tok.text()
    inp = input("? ")
    inp = inp.strip()
    state.var[var] = inp

def labels(overall):
    lab = {}
    for i in range(len(overall)):
        tok = overall[i]
        if len(tok) > 1:
            if tok[0].kind() == GrinTokenKind.IDENTIFIER:
                if tok[1].kind() == GrinTokenKind.COLON:
                    name = tok[0].text().upper()
                    lab[name] = i
    return lab

def implement_goto(n, state):
    tok = n[1]
    kind = tok.kind()
    if kind == GrinTokenKind.LITERAL_INTEGER:
        step = tok.value()
        if step == 0:
            raise ValueError("0 is not allowed")
        new = state.line + step
        if new < 0 or new >= len(state.program):
            raise ValueError("Invalid")
        state.line = new
    elif (kind == GrinTokenKind.IDENTIFIER) or (kind == GrinTokenKind.LITERAL_STRING):
        if kind == GrinTokenKind.IDENTIFIER:
            targ = tok.text().upper()
        else:
            targ = tok.value().upper()
        if targ not in state.labels:
            raise ValueError("Label is not found")
        state.line = state.labels[targ] -1
    else:
        raise ValueError("Invalid")

def implement_gosub(n, state):
    nxt_line = state.line + 1
    state.points.append(nxt_line)
    implement_goto(n, state)

def implement_return(state):
    if len(state.points) == 0:
        raise ValueError("Can't return")
    return_line = state.points.pop()
    state.line = return_line






