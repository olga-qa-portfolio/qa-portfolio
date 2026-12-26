def check_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")

    return age >= 18


def check_age(age):
    if isinstance(age, bool) or not isinstance(age, int):
        raise TypeError("Age must be an integer")

    if age < 0:
        raise ValueError("Age cannot be negative")

    return age >= 18