principle = 0
rate = 0
time = 0

while principle <=0:
    principle = float(input("Enter the principle amount: "))
    if principle <=0:
        print("--------------------------")
        print("Principle amount must be greater than 0. Please try again.")


while rate <=0:
    rate = float(input("Enter the rate of interest: "))
    if rate <=0:
        print("--------------------------")
        print("rate of interest must be greater than 0. Please try again.")
  


while time <=0:
    time = int(input("Enter the time: "))
    if time <=0:
        print("--------------------------")
        print("time must be greater than 0. Please try again.")
    

print("--------------------------")   


last_amount = pow(principle *(1+rate/100), time)

print(f"The amount after {time} years is:{last_amount:,.2f}")