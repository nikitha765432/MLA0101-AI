states = ['Room A', 'Room B', 'Room C']

print("Partially Observable Environment")

for state in states:
    print("Agent is checking:", state)

    if state == 'Room C':
        print("Goal found!")
        break
    else:
        print("Goal not found")
