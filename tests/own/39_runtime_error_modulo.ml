# Modulo by zero
# expect ast: (% 7 (- 3 3))
# expect check: OK
# expect static: RUNTIME ERROR: modulo by zero
# expect dynamic: RUNTIME ERROR: modulo by zero
7 % (3 - 3)
