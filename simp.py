
principal = float(input("Enter principal amount: "))
rate = float(input("Enter interest rate (in %): "))
time = float(input("Enter time (in years): ")
si_interest = (principal * rate * time) / 100
si_total_amount = principal + si_interest

# Print results
print("\nSimple Interest:")
print(f"Interest: {si_interest}")
print(f"Total Amount: {si_total_amount}")

