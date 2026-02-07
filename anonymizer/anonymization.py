import pandas as pd

# -----------------------------
# Phone number masking
# -----------------------------
def mask_phone(phone):
    phone = str(phone)
    return phone[:2] + "XXXX" + phone[-2:]


# -----------------------------
# Email masking
# -----------------------------
def mask_email(email):
    parts = email.split("@")
    return parts[0][0] + "***@" + parts[1]


# -----------------------------
# Age generalization
# -----------------------------
def generalize_age(age):
    age = int(age)

    if age <= 20:
        return "15-20"
    elif age <= 25:
        return "20-25"
    elif age <= 30:
        return "25-30"
    else:
        return "30+"


# -----------------------------
# City generalization
# -----------------------------
def generalize_city(city):
    north = ["Delhi", "Noida", "Gurgaon"]
    west = ["Mumbai", "Pune"]
    south = ["Chennai", "Bangalore"]

    if city in north:
        return "North India"
    elif city in west:
        return "West India"
    elif city in south:
        return "South India"
    else:
        return "Other Region"


# -----------------------------
# Main anonymization function
# -----------------------------
def anonymize_dataset(df):
    df = df.copy()

    # Suppression
    df.drop(columns=["Name"], inplace=True)

    # Masking
    df["Phone"] = df["Phone"].apply(mask_phone)
    df["Email"] = df["Email"].apply(mask_email)

    # Generalization
    df["Age"] = df["Age"].apply(generalize_age)
    df["City"] = df["City"].apply(generalize_city)

    return df
