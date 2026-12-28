# With dynamic scoping, b is an int when f is called
# expect ast: (let b true (fun f n (if b n 0) (let b 5 (call f 7))))
# expect check: OK
# expect static: 7
# expect dynamic: RUNTIME ERROR: expected a boolean, found an integer
let b = true in
let fun f(n) = if b then n else 0 in
let b = 5 in
f(7)
