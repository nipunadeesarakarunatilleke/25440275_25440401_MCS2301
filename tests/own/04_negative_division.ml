# Division rounds toward zero; % has the sign of the left operand
# expect ast: (let a (neg 7) (and (== (/ a 2) (neg 3)) (== (% a 2) (neg 1))))
# expect check: OK
# expect static: true
# expect dynamic: true
let a = -7 in
a / 2 == -3 and a % 2 == -1
