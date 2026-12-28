# x is visible only inside the brackets
# expect ast: (+ (let x 1 x) x)
# expect check: TYPE ERROR: undeclared variable 'x'
(let x = 1 in x) + x
