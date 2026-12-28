# Functions are not recursive, so f is unknown in its own body
# expect ast: (fun f n (if (< n 1) 0 (call f (- n 1))) (call f 3))
# expect check: TYPE ERROR: undeclared function 'f'
let fun f(n) = if n < 1 then 0 else f(n - 1) in f(3)
