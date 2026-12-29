
# Condition-based cleaning optimization

U_clean = 1000
fouling_rate = 0.0000075
cleaning_effectiveness = 0.8
simulation_days = 160

Q_clean = 270
operating_hours = 24
energy_price = 0.10
cleaning_cost = 500

minimum_cost = float("inf")
best_threshold = 0

for threshold in range(500, 1000):

    Rf = 0
    energy_loss = 0
    cleaning_count = 0

    for day in range(1, simulation_days + 1):

        Rf = Rf + fouling_rate
        U = 1 / (1 / U_clean + Rf)

        Q = Q_clean * U / U_clean
        energy_loss += (Q_clean - Q) * operating_hours

        if U <= threshold and day < simulation_days:
            Rf = Rf * (1 - cleaning_effectiveness)
            cleaning_count += 1

    energy_cost = energy_loss * energy_price
    maintenance_cost = cleaning_count * cleaning_cost
    total_cost = energy_cost + maintenance_cost

    if total_cost < minimum_cost:
        minimum_cost = total_cost
        best_threshold = threshold
        best_count = cleaning_count

print("Best U threshold:", best_threshold)
print("Number of cleanings:", best_count)
print("Minimum total cost ($):", round(minimum_cost, 2))

print("Fixed-interval cost ($):", 12914.82)
print("Cost difference ($):", round(12914.82 - minimum_cost, 2))
