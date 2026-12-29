
# Economic optimization of heat exchanger cleaning

U_clean = 1000
fouling_rate = 0.0000075
cleaning_effectiveness = 0.8
simulation_days = 160

# Assumed economic and operating parameters
Q_clean = 270
operating_hours = 24
energy_price = 0.10
cleaning_cost = 500

intervals = range(1, 161)
minimum_cost = float("inf")
best_interval = 0

for interval in intervals:
    Rf = 0
    energy_loss = 0
    cleaning_count = 0

    for day in range(1, simulation_days + 1):
        Rf = Rf + fouling_rate
        U = 1 / (1 / U_clean + Rf)

        Q = Q_clean * U / U_clean
        energy_loss += (Q_clean - Q) * operating_hours

        if day % interval == 0 and day < simulation_days:
            Rf = Rf * (1 - cleaning_effectiveness)
            cleaning_count += 1

    energy_cost = energy_loss * energy_price
    maintenance_cost = cleaning_count * cleaning_cost
    total_cost = energy_cost + maintenance_cost

    print("Cleaning interval:", interval, "days")
    print("Energy loss (kWh):", round(energy_loss, 2))
    print("Energy cost ($):", round(energy_cost, 2))
    print("Maintenance cost ($):", maintenance_cost)
    print("Total cost ($):", round(total_cost, 2))
    print()

    if total_cost < minimum_cost:
        minimum_cost = total_cost
        best_interval = interval

print("Best cleaning interval:", best_interval, "days")
print("Minimum total cost ($):", round(minimum_cost, 2))
