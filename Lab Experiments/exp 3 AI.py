monkey = "door"
box = "window"
banana = "center"
has_banana = False

print("Monkey is at", monkey)
print("Monkey moves to the box")

monkey = box

print("Monkey pushes the box to", banana)
monkey = banana
box = banana

print("Monkey climbs the box")

print("Monkey grabs the banana")
has_banana = True

if has_banana:
    print("Monkey got the banana successfully")
