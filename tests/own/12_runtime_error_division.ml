# The program is type-correct, but it divides by zero when it runs
# expect ast: (let x 5 (/ 10 (- x 5)))
# expect check: OK
# expect static: RUNTIME ERROR: division by zero
# expect dynamic: RUNTIME ERROR: division by zero
let x = 5 in
10 / (x - 5)
