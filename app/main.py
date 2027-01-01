from nasem_2021_nutrient_evaluation.models.cattle import DairyCow

# Create a dairy cow object
cow = DairyCow(
    ear_tag="4749",
    breed="Holstein Friesian",
    body_weight=450,
    body_condition_score=2.0,
    parity=2,
    days_in_milk=120,
    milk_yield=24.5,
    is_pregnant=False,
    group="A1",
)


# Display cow information
cow.display_summary()
