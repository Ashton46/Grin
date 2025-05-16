from grin.token import GrinTokenKind
def implement_math(a, n, state):
    var_tok = n[1]
    val_tok = n[2]
    name = var_tok.text()
    if name in state.var:
        curr = state.var[name]
    else:
        curr = 0
    if val_tok.kind() == GrinTokenKind.IDENTIFIER:
        other_name = val_tok.text()
        if other_name in state.var:
            val = state.var[other_name]
        else:
            val = 0
    else:
        val = val_tok.value()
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
        state.var[name] = curr / val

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

def implement_condition(n, state, handler):
    if len(n) > 3:
        if n[-2].text() == "IF":
            left_tok = n[-3]
            right_tok = n[-1]
            if left_tok.kind() == GrinTokenKind.IDENTIFIER:
                left = state.var.get(left_tok.text(), 0)
            else:
                left = left_tok.value()
            if right_tok.kind() == GrinTokenKind.IDENTIFIER:
                right = state.var.get(right_tok.text(), 0)
            else:
                right = right_tok.value()
            a = n[-2].text()
            if not conditions(left, a, right):
                state.line = state.line + 1
                return False
            new = []
            for i in range(0, len(n) - 3):
                new.append(n[i])
            new.append(n[-1])
            n[:] = new
    return True




