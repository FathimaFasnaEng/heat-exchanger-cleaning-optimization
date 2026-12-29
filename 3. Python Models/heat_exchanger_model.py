
# Heat Exchanger Fouling and Cleaning Model

# Input parameters
U_clean = 1000
fouling_rate = 0.0000075
cleaning_interval = 40
cleaning_effectiveness = 0.8
simulation_days = 160

# Initial fouling resistance
Rf = 0

# Simulation
print("Day", "Fouling Resistance", "Overall U")

for day in range(simulation_days + 1):

    if day > 0:
        Rf = Rf + fouling_rate

        if day % cleaning_interval == 0:
            Rf = Rf * (1 - cleaning_effectiveness)

    U = 1 / (1 / U_clean + Rf)

    print(day, round(Rf, 8), round(U, 2))
