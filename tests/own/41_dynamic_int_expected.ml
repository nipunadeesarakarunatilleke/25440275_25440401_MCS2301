# With dynamic scoping, x is a bool when f is called
# expect ast: (let x 1 (fun f n (+ n x) (let x true (call f 1))))
# expect check: OK
# expect static: 2
# expect dynamic: RUNTIME ERROR: expected an integer, found a boolean
let x = 1 in
let fun f(n) = n + x in
let x = true in
f(1)
