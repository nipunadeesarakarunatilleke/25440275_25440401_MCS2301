# With dynamic scoping, g is an int when f calls it
# expect ast: (fun g n n (fun f n (call g n) (let g 5 (call f 1))))
# expect check: OK
# expect static: 1
# expect dynamic: RUNTIME ERROR: 'g' is not a function
let fun g(n) = n in
let fun f(n) = g(n) in
let g = 5 in
f(1)
