# A function must return an int
# expect ast: (fun f n (< n 2) (call f 1))
# expect check: TYPE ERROR: body of function 'f' must be int, found bool
let fun f(n) = n < 2 in f(1)
