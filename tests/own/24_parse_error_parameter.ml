# A function needs one parameter
# expect ast: PARSE ERROR at 3:11: expected ident
let fun f() = 1 in f(1)
