bill_count = int(input("Enter number of bills in shift: "))

max_bill = 0
min_bill = 0

for i in range(1, bill_count + 1):
    bill_value = int(input(f"Enter value of bill {i}: "))

    if i == 1:
        max_bill = bill_value
        min_bill = bill_value
    else:
        if bill_value > max_bill:
            max_bill = bill_value

        if bill_value < min_bill:
            min_bill = bill_value

print("\n--- RIKKEI STORE SHIFT AUDIT RESULT ---")
print(f"Highest bill value: {max_bill} VND")
print(f"Lowest bill value: {min_bill} VND")