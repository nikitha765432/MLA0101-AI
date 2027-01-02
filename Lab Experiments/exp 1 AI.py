temperature = int(input("Enter temperature: "))
light = input("Is it dark? (yes/no): ")
motion = input("Is motion detected? (yes/no): ")

if temperature > 30:
    print("Action: Turn ON AC")
else:
    print("Action: Turn OFF AC")

if light == "yes":
    print("Action: Turn ON Lights")
else:
    print("Action: Turn OFF Lights")

if motion == "yes":
    print("Action: Security Alert")
else:
    print("Action: Home is Safe")
