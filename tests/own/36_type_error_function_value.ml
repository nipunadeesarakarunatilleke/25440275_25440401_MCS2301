# A function cannot be used as a value
# expect ast: (fun f n n (+ f 1))
# expect check: TYPE ERROR: function 'f' used as a value
let fun f(n) = n in f + 1
