import nasem_dairy as nd

# Load demonstration inputs
diet, animal, equations, infusion = nd.demo("lactating_cow_test")

# Run NASEM
output = nd.nasem(
    user_diet=diet,
    animal_input=animal,
    equation_selection=equations,
    infusion_input=infusion,
)

# Inspect nutrient contributions from individual feed ingredients

feed_variables = [
    "Fd_CPIn",
    "Fd_RDP",
    "Fd_RDPIn",
    "Fd_RUP",
    "Fd_RUPIn",
    "Fd_idRUPIn",
]

for variable in feed_variables:
    print(f"\n=== {variable} ===")
    print(output.get_value(variable))


# Inspect total diet and animal protein values

diet_variables = [
    "Dt_CPIn",
    "Dt_RDPIn",
    "Dt_RUPIn",
    "Dt_idRUPIn",
    "An_RDPIn_g",
    "An_RUPIn_g",
    "An_MPIn_g",
    "An_MPuse_g_Trg",
]

for variable in diet_variables:
    print(f"\n{variable}:")
    print(output.get_value(variable))


# Inspect RDP results
print("\n=== RDP VARIABLES ===")
print(output.search("RDP"))

# Inspect RUP results
print("\n=== RUP VARIABLES ===")
print(output.search("RUP"))

# Inspect microbial protein
print("\n=== MICROBIAL PROTEIN ===")
print(output.search("MiCP"))

# Inspect digestibility
print("\n=== DIGESTIBILITY ===")
print(output.search("DigNDF"))
