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
