import random

subjects = [
    "SRK",
    "VK",
    "Modi",
    "BTS",
    "JK",
    "RM",
    "V"
]

actions = [
    "launches",
    "dances with",
    "declares war on",
    "orders",
    "celebrates",
    "eats"
]

places = [
    "at Red Fort",
    "a plate of samosa",
    "at Haridwar",
    "at a concert",
    "during an IPL match",
    "in a train"
]

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)

    headline = f"BREAKING NEWS: {subject} {action} {place}"
    print("\n", headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\nThank you for using the headline generator!")
