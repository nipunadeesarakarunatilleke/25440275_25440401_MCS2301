# The inner x ends at the closing bracket
# expect ast: (let x 1 (+ (let x 2 (* x 10)) x))
# expect check: OK
# expect static: 21
# expect dynamic: 21
let x = 1 in
(let x = 2 in x * 10) + x
