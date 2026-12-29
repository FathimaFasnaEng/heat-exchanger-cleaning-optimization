
# Effect of cleaning interval on heat transfer performance

U_clean = 1000
fouling_rate = 0.0000075
cleaning_effectiveness = 0.8
simulation_days = 160

intervals = [10, 20, 30, 40, 60, 80]

for interval in intervals:

    Rf = 0
    total_U = 0
    cleaning_count = 0

    for day in range(1, simulation_days + 1):

        Rf = Rf + fouling_rate

        if day % interval == 0:
            Rf = Rf * (1 - cleaning_effectiveness)
            cleaning_count += 1

        U = 1 / (1 / U_clean + Rf)
        total_U += U

    average_U = total_U / simulation_days

    print("Cleaning interval:", interval, "days")
    print("Average U:", round(average_U, 2))
    print("Number of cleanings:", cleaning_count)
    print()
