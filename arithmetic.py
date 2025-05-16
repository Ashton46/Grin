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
        last_n = n[-2]
        if last_n == "IF":
            con_left = n[-3]
            con_a = n[-2]
            con_right = n[-1]
            left_val = parse(con_left, state)
            a = con_a
            right_val = parse(con_right, state)
            check = conditions(left_val, a, right_val)
            if not check:
                state.line = state.line + 1
                return False
            new_n = []
            for i in range(0, len(n)-3):
                new_n.append(n[i])
            new_n.append(n[len(n)-1])
            n[:] = new_n
    return True




