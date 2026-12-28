# not binds tighter than and, which binds tighter than or
# expect ast: (or (and (not (< 1 2)) true) (== 2 2))
# expect check: OK
# expect static: true
# expect dynamic: true
not 1 < 2 and true or 2 == 2
