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




