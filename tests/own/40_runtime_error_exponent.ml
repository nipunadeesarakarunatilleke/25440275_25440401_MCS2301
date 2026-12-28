# The exponent is negative
# expect ast: (^ 2 (- 1 3))
# expect check: OK
# expect static: RUNTIME ERROR: negative exponent
# expect dynamic: RUNTIME ERROR: negative exponent
2 ^ (1 - 3)
