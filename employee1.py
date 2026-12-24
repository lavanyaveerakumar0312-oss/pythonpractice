names = [
    "Arun Kumar",
    "Priya Sharma",
    "Karthik Raj",
    "Arun Kumar",
    "Divya"
]
tickets = ["A101", "A102", "A103", "A104", "A105"]
search = input("Enter ticket number to search: ")
cancel = input("Enter ticket number to cancel: ")
letter = input("Enter starting letter: ")
if search in tickets:
    index = tickets.index(search)
    print("\nPassenger Found")
    print("Name:", names[index])
    print("Ticket:", tickets[index])
else:
    print("\nPassenger Not Found")
if cancel in tickets:
    index = tickets.index(cancel)
    names.pop(index)
    tickets.pop(index)
    print("\nTicket cancelled successfully")
else:
    print("\nTicket not found")
print("\nRemaining Passengers:")
for i in range(len(names)):
    print(names[i], "-", tickets[i])
print("\nPassengers Starting With", letter + ":")
for name in names:
    if name.startswith(letter):
        print(name)
duplicates = []
for name in names:
    if names.count(name) > 1 and name not in duplicates:
        duplicates.append(name)
print("\nDuplicate Passenger Names:")
print(duplicates)
print("\nReverse Boarding List:")
for name in reversed(names):
    print(name)