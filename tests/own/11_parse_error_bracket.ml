# The closing bracket is missing before else
# expect ast: PARSE ERROR at 4:22: expected )
let x = 2 in
if x < 3 then (x + 1 else 0