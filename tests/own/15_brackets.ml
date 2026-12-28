# Brackets override precedence
# expect ast: (* (+ 1 2) (^ 2 (- 3 1)))
# expect check: OK
# expect static: 12
# expect dynamic: 12
(1 + 2) * 2 ^ (3 - 1)