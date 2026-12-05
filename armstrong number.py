print("===== ARMSTRONG NUMBER CHECKER =====")

value_text = input("Enter a number: ")

length = len(value_text)
print(f"Number of digits: {length}")

running_sum = 0

for ch in value_text:
    raised = int(ch) ** length
    print(f"{ch} to the power {length} = {raised}")
    running_sum += raised

print(f"Sum of the powers = {running_sum}")

if running_sum == int(value_text):
    print(f"{value_text} is an Armstrong number.")
else:
    print(f"{value_text} is not an Armstrong number.")