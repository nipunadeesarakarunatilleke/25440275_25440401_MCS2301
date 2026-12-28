# The condition of an if must be bool
# expect ast: (if 1 2 3)
# expect check: TYPE ERROR: condition of 'if' must be bool, found int
if 1 then 2 else 3
