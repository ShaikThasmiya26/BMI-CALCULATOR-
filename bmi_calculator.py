def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """BMI = weight (kg) / height (m) squared."""
    return weight_kg / height_m ** 2


def category(bmi: float) -> str:
    if bmi <= 18.5:
        return "Underweight"
    if bmi <= 24.9:
        return "Healthy"
    if bmi <= 29.9:
        return "Overweight"
    return "Obese"


if __name__ == "__main__":
    try:
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in meters: "))
    except ValueError:
        raise SystemExit("Please enter numbers only.")
    if weight <= 0 or height <= 0:
        raise SystemExit("Weight and height must be greater than zero.")

    bmi = calculate_bmi(weight, height)
    print(f"Your BMI is {bmi:.1f}: {category(bmi)}")
