# not needs a bool operand
# expect ast: (not 5)
# expect check: TYPE ERROR: operand of 'not' must be bool, found int
not 5
