
def calculate_fine(late_days, book_type="standard", premium=False):

    fine = 0

    if book_type == "standard":

        if late_days <= 5:
            fine = late_days * 5
        else:
            fine = (5 * 5) + ((late_days - 5) * 10)

    elif book_type == "reference":
        fine = late_days * 20

    else:
        return "Invalid book type"

    if premium:
        fine = fine - (fine * 0.20)

    return fine


# Test Cases

print(calculate_fine(3))
print(calculate_fine(7))
print(calculate_fine(4, "reference"))
print(calculate_fine(7, "standard", True))
print(calculate_fine(5, "reference", True))
