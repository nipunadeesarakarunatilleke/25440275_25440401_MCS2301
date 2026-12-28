# A variable cannot be called
# expect ast: (let x 1 (call x 2))
# expect check: TYPE ERROR: 'x' is not a function
let x = 1 in x(2)
