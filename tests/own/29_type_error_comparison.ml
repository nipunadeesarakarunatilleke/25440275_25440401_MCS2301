# == compares integers only
# expect ast: (== true false)
# expect check: TYPE ERROR: left operand of '==' must be int, found bool
true == false
