from grin.token import GrinTokenKind
def implement_let(n, state):
    var_tok = n[1]
    val_tok = n[2]
    var_name = var_tok.text()
    kind = val_tok.kind()
    if kind == GrinTokenKind.LITERAL_STRING:
        state.var[var_name] = val_tok.value()
    elif kind == GrinTokenKind.IDENTIFIER:
        other_name = val_tok.text()
        state.var[var_name] = state.var.get(val_tok.text(), 0)
    else:
        state.var[var_name] = val_tok.value()

