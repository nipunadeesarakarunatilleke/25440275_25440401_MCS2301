# and / or group from the left
# expect ast: (or (or false false) (and (and true true) false))
# expect check: OK
# expect static: false
# expect dynamic: false
false or false or true and true and false
