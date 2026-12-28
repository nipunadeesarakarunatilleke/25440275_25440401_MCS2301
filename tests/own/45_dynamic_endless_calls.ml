# With dynamic scoping, the second f calls itself without end
# expect ast: (fun f n n (fun f n (call f n) (call f 1)))
# expect check: OK
# expect static: 1
# expect dynamic: RUNTIME ERROR: too many nested calls
let fun f(n) = n in
let fun f(n) = f(n) in
f(1)
