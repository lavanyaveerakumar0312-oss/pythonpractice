names = []
emails = []

n = int(input("Enter number of employee names: "))

for i in range(n):
    name = input()
    names.append(name)

    username = name.lower().replace(" ", "")

    original_username = username
    count = 1

    while username in emails:
        username = original_username + str(count)
        count += 1

    emails.append(username)

print("\n========== EMPLOYEE EMAIL GENERATOR ==========\n")

print("Employee Name        Username             Email")
print("---------------------------------------------------------------------------")

for i in range(n):
    print(f"{names[i].lower():20} {emails[i]:20} {emails[i]}@company.com")

print("---------------------------------------------------------------------------")