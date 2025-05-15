from command import parse
def implement_print(part, state):
    val = ""
    for i in range(1, len(part)):
        val = val + part[i]
        if i != len(part):
            val = val + " "
    result = parse(val, state)
    print(result)


