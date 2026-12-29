
# Sensitivity analysis of optimum cleaning interval

U_clean = 1000
Q_clean = 270
operating_hours = 24
simulation_days = 160

# Scenario, fouling rate, effectiveness,
# energy price, cleaning cost

scenarios = [
    ["Base case", 0.0000075, 0.8, 0.10, 500],
    ["Lower effectiveness", 0.0000075, 0.6, 0.10, 500],
    ["Perfect cleaning", 0.0000075, 1.0, 0.10, 500],
    ["Lower fouling rate", 0.00000375, 0.8, 0.10, 500],
    ["Higher fouling rate", 0.000015, 0.8, 0.10, 500],
    ["Lower cleaning cost", 0.0000075, 0.8, 0.10, 250],
    ["Higher cleaning cost", 0.0000075, 0.8, 0.10, 1000],
    ["Lower energy price", 0.0000075, 0.8, 0.05, 500],
    ["Higher energy price", 0.0000075, 0.8, 0.20, 500]
]

for scenario in scenarios:

    name, fouling_rate, effectiveness, energy_price, cleaning_cost = scenario

    minimum_cost = float("inf")

    for interval in range(1, 161):

        Rf = 0
        energy_loss = 0
        cleaning_count = 0

        for day in range(1, simulation_days + 1):

            Rf += fouling_rate
            U = 1 / (1 / U_clean + Rf)

            Q = Q_clean * U / U_clean
            energy_loss += (Q_clean - Q) * operating_hours

            if day % interval == 0 and day < simulation_days:
                Rf *= (1 - effectiveness)
                cleaning_count += 1

        total_cost = energy_loss * energy_price + cleaning_count * cleaning_cost

        if total_cost < minimum_cost:
            minimum_cost = total_cost
            best_interval = interval

    print(name)
    print("Best interval:", best_interval, "days")
    print("Minimum cost ($):", round(minimum_cost, 2))
    print()
