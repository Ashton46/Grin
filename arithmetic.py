from grin.token import GrinTokenKind


def implement_math(a, n, state):
    var_tok = n[1]
    val_tok = n[2]
    name = var_tok.text()
    curr = state.var.get(name, 0)
    if val_tok.kind() == GrinTokenKind.IDENTIFIER:
        val = state.var.get(val_tok.text(), 0)
    else:
        val = val_tok.value()
    if not isinstance(curr, (int, float, str)) or not isinstance(val, (int, float, str)):
        raise ValueError("Invalid operand types")
    try:
        if a == "ADD":
            if isinstance(curr, str) and isinstance(val, str):
                state.var[name] = curr + val
            else:
                state.var[name] = curr + val
        elif a == "SUB":
            state.var[name] = curr - val
        elif a == "MULT":
            if isinstance(curr, str) and isinstance(val, int) and val >= 0:
                state.var[name] = curr * val
            elif isinstance(val, str) and isinstance(curr, int) and curr >= 0:
                state.var[name] = val * curr
            else:
                state.var[name] = curr * val
        elif a == "DIV":
            if val == 0:
                raise ValueError("Cannot divide by 0")
            if isinstance(curr, int) and isinstance(val, int):
                state.var[name] = curr // val
            else:
                state.var[name] = curr / val
    except TypeError as e:
        raise ValueError(f"Invalid operation")
def conditions(left, a, right):
    if a == "=":
        if left == right:
            return True
        else:
            return False
    elif a == "<>":
        if left != right:
            return True
        else:
            return False
    elif a == "<":
        if left < right:
            return True
        else:
            return False
    elif a == "<=":
        if left <= right:
            return True
        else:
            return False
    elif a == ">":
        if left > right:
            return True
        else:
            return False
    elif a == ">=":
        if left >= right:
            return True
        else:
            return False
    else:
        raise ValueError("Unknown condition")

def implement_condition(n, state, handle=None):
    if len(n) <= 3 or n[-2].text() != "IF":
        return True
