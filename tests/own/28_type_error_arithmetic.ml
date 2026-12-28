# Arithmetic needs int operands
# expect ast: (* 2 (< 1 2))
# expect check: TYPE ERROR: right operand of '*' must be int, found bool
2 * (1 < 2)
