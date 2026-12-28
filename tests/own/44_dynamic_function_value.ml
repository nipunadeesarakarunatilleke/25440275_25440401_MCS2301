# With dynamic scoping, x is a function when f is called
# expect ast: (let x 1 (fun f n (+ n x) (fun x n n (call f 1))))
# expect check: OK
# expect static: 2
# expect dynamic: RUNTIME ERROR: function 'x' used as a value
let x = 1 in
let fun f(n) = n + x in
let fun x(n) = n in
f(1)
