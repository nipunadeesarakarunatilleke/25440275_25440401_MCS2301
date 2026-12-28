# Static scoping uses bonus = 4 from the function's definition environment.
# Dynamic scoping uses bonus = 9 from the function's call environment.
# expect ast: (let bonus 4 (fun calculate n (+ n bonus) (let bonus 9 (call calculate 2))))
# expect check: OK
# expect static: 6
# expect dynamic: 11
let bonus = 4 in
let fun calculate(n) = n + bonus in
let bonus = 9 in
calculate(2)