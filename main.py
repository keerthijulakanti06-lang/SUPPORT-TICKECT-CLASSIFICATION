
print("==========================================")
print("       SUPPORT TICKET CLASSIFICATION")
print("==========================================")

tickets = []

high = 0
medium = 0
low = 0

n = int(input("Enter number of tickets: "))

# Collect customer tickets
for i in range(n):

    print("\nTicket", i + 1)

    name = input("Enter customer name: ")
    issue = input("Enter customer problem: ")

    # Classify customer problem
    if "payment" in issue.lower():
        category = "Payment Issue"
        priority = "High"
        high += 1

    elif "login" in issue.lower():
        category = "Login Issue"
        priority = "Medium"
        medium += 1

    elif "delivery" in issue.lower():
        category = "Delivery Issue"
        priority = "Medium"
        medium += 1

    elif "refund" in issue.lower():
        category = "Refund Issue"
        priority = "High"
        high += 1

    elif "password" in issue.lower():
        category = "Password Issue"
        priority = "Medium"
        medium += 1

    elif "app" in issue.lower():
        category = "Application Issue"
        priority = "Low"
        low += 1

    else:
        category = "General Issue"
        priority = "Low"
        low += 1

    status = "Open"

    tickets.append([name, issue, category, priority, status])

# Display all tickets
print("\n========== FINAL TICKET REPORT ==========")

for ticket in tickets:

    print("\nCustomer:", ticket[0])
    print("Problem:", ticket[1])
    print("Category:", ticket[2])
    print("Priority:", ticket[3])
    print("Status:", ticket[4])

# Display summary
print("\n========== TICKET SUMMARY ==========")

print("Total Tickets:", n)
print("High Priority:", high)
print("Medium Priority:", medium)
print("Low Priority:", low)

# Search customer ticket
search_name = input("\nEnter customer name to search: ")

found = False

for ticket in tickets:

    if ticket[0].lower() == search_name.lower():

        print("\n========== TICKET FOUND ==========")

        print("Customer:", ticket[0])
        print("Problem:", ticket[1])
        print("Category:", ticket[2])
        print("Priority:", ticket[3])
        print("Status:", ticket[4])

        found = True

if found == False:
    print("\nCustomer ticket not found!")

print("\n==========================================")
print("       THANK YOU FOR USING OUR SYSTEM")
print("==========================================")
