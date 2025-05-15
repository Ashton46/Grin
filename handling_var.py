from command import parse
def implement_print(n, state):
    val = ""
    for i in range(1, len(n)):
        val = val + n[i]
        if i != len(n):
            val = val + " "
    result = parse(val, state)
    print(result)
def implement_innum(n, state):
    var = n[1]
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
    var = n[1]
    inp = input("? ")
    inp = inp.strip()
    state.var[var] = inp

def labels(program):
    labels = {}
    idx = 0
    for i in program:
        if ":" in i:
            n = i.split(":", 1)
            label = n[0]
            label = label.strip()
            labels[label] = idx
        idx = idx + 1
    return labels

def implement_goto(n, state):
    target = ""
    for i in range(1, len(n)):
        target = target + n[i]
        if i != len(n) - 1:
            target = target + " "
    if target.isidigit():
        step = int(target)
        if step == 0:
            raise ValueError("O is not allowed")
        new_line = state.line + step -1
        state.line = new_line
    else:
        line_num = state.labels[target]
        state.line = line_num

def implement_gosub(n, state):
    nxt_line = state.line + 1
    state.points.append(nxt_line)
    implement_goto(n, state)

def implement_return(n, state):
    if len(state.points) == 0:
        raise ValueError("Can't return")
    return_line = state.points.pop()
    state.line = return_line






