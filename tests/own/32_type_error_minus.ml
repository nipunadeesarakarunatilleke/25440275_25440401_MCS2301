# Unary minus needs an int operand
# expect ast: (neg true)
# expect check: TYPE ERROR: operand of unary '-' must be int, found bool
-true
