def parse(value, state):
    if isinstance(value, str):
        if value.startswith('"'):
            if value.endswith('"'):
                new_value = value[1:len(value)-1]
                return new_value
        if value in state.var:
            return state.var[value]
        try:
            if "." in value:
                float_val = float(value)
                return float_val
            else:
                int_val = int(value)
                return int_val
        except ValueError:
            return value
    else:
        return value
def implement_let(n, state):
    vari = n[1]
    val = ""
    for i in range(2, len(n)):
        val = val + n[i]
        if i != len(n)-1:
            val = val + " "
    result = parse(val, state)
    state.var[vari] = result

