# - and / group from the left
# expect ast: (+ (- (- 20 5) 3) (/ (/ 16 4) 2))
# expect check: OK
# expect static: 14
# expect dynamic: 14
20 - 5 - 3 + 16 / 4 / 2