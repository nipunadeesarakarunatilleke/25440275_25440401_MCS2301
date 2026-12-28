# Static scoping uses points = 3 from add_points's definition environment.
# Dynamic scoping uses points = 8 from wrapper's call environment.
# expect ast: (let points 3 (fun add_points extra (+ extra points) (fun wrapper points (call add_points 2) (call wrapper 8))))
# expect check: OK
# expect static: 5
# expect dynamic: 10
let points = 3 in
let fun add_points(extra) = extra + points in
let fun wrapper(points) = add_points(2) in
wrapper(8)
