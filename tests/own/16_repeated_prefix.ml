# not and unary minus can be repeated; the else branch is used
# expect ast: (let b true (if (not (not (not b))) 1 (neg (neg 2))))
# expect check: OK
# expect static: 2
# expect dynamic: 2
let b = true in
if not not not b then 1 else - - 2