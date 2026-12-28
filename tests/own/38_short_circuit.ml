# and / or skip the right operand when the left one decides
# expect ast: (or (and false (== (/ 1 0) 1)) (or true (== (/ 1 0) 1)))
# expect check: OK
# expect static: true
# expect dynamic: true
(false and 1 / 0 == 1) or (true or 1 / 0 == 1)
