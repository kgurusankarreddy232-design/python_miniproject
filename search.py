"""search.py - data loading and search features for the Pharmacy Medicine Search project."""


class EmptySearchError(Exception):
    """Raised when the user gives an empty search text (custom exception)."""


class Medicine:
    """One medicine record."""

    def __init__(self, med_id, name, category, price, stock, expiry, prescription):
        self.med_id = med_id
        self.name = name
        self.category = category
        self.price = price
        self.stock = stock
        self.expiry = expiry
        self.prescription = prescription

    def __str__(self):  # special method: controls how print() shows the object
        rx = "Rx needed" if self.prescription == "Yes" else "No Rx"
        return (f"{self.med_id:<6}{self.name:<22}{self.category:<12}"
                f"Rs.{self.price:<8.2f}Stock:{self.stock:<5}Exp:{self.expiry}  {rx}")


def load_medicines(filename="pharmacy.txt"):
    """Read the file and return a list of Medicine objects. Bad lines are skipped."""
    medicines = []
    skipped = 0
    with open(filename, "r") as file:          # raises FileNotFoundError if missing
        lines = file.readlines()
    for line in lines[1:]:                      # slicing: skip the header line
        parts = line.strip().split(",")
        if len(parts) != 7:
            skipped += 1
            continue
        try:
            med = Medicine(parts[0], parts[1], parts[2],
                           float(parts[3]), int(parts[4]), parts[5], parts[6])
            medicines.append(med)
        except ValueError:                      # price or stock is not a number
            skipped += 1
    return medicines, skipped


def clean_text(text):
    """Strip spaces and reject empty input."""
    text = text.strip()
    if text == "":
        raise EmptySearchError("Search text cannot be empty.")
    return text.lower()


def search_by_name(medicines, text):
    """Feature 1 + 2: part of the name, ignoring capital/small letters."""
    text = clean_text(text)
    return [m for m in medicines if text in m.name.lower()]


def search_by_id(medicines, med_id):
    """Feature 3: exact ID match (e.g. m005 or M005)."""
    med_id = clean_text(med_id)
    for m in medicines:
        if m.med_id.lower() == med_id:
            return m
    return None