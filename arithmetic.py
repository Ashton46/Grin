from command import parse
def implement_math(a, n, state):
    var = n[1]
    val_str = ""
    for i in range(2, len(n)):
        val_str = val_str + n[i]
        if i != len(n) - 1:
            val_str = val_str + " "
    val = parse(val_str, state)
    if var in state.var:
        curr = state.var[var]
    else:
        curr = 0
    if a == "ADD":
        result = curr + val
        state.var[var] = result
    elif a == "SUB":
        result = curr - val
        state.var[var] = result
    elif a == "MULT":
        result = curr * val
        state.var[var] = result
    elif a == "DIV":
        if val == 0:
            raise ValueError("Cannot divide by 0")
        result = curr / val
        state.var[var] = result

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



