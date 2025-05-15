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
def implement_let(part, state):
    vari = part[1]
    val = ""
    for i in range(2, len(part)):
        val = val + part[i]
        if i != len(part)-1:
            val = val + " "
    result = parse(val, state)
    state.var[vari] = result

