# One function calls another; no name is redefined, so both modes agree
# expect ast: (fun square n (* n n) (fun next m (+ (call square m) 1) (call next (call next 2))))
# expect check: OK
# expect static: 26
# expect dynamic: 26
let fun square(n) = n * n in
let fun next(m) = square(m) + 1 in
next(next(2))