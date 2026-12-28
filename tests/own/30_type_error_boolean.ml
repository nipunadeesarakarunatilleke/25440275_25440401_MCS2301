# and needs bool operands
# expect ast: (and 1 true)
# expect check: TYPE ERROR: left operand of 'and' must be bool, found int
1 and true
