"""
backend.py - YOUR part of DesiBite.

Write the three functions below. The website (app.py) already calls them,
so as soon as they work, the whole site works.

If you get stuck, open backend_solution.py and look at the finished version.
Try each function yourself first, and test it in the terminal with:
    python backend.py
"""
import pandas as pd

CSV_PATH = "food.csv"

# How much each portion size multiplies the nutrition values.
PORTION_FACTORS = {"Small": 0.75, "Medium": 1.0, "Large": 1.5}

NUTRIENTS = ["calories", "protein", "carbs", "fat"]


def load_data():
    """TODO 1: read food.csv and return a clean pandas DataFrame.

    Steps:
      1. df = pd.read_csv(CSV_PATH)
      2. Clean the column names:  df.columns = df.columns.str.strip().str.lower()
      3. Make sure the nutrition columns are numbers:
             for col in NUTRIENTS:
                 df[col] = pd.to_numeric(df[col], errors="coerce")
      4. Drop rows with missing values:  df = df.dropna(subset=["dish"] + NUTRIENTS)
      5. Return df

    The DataFrame must have the columns: dish, serving, calories, protein, carbs, fat, source
    """
    df = pd.read_csv(CSV_PATH)
    df.columns = df.columns.str.strip().str.lower()
    for col in NUTRIENTS:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["dish"] + NUTRIENTS)
    return df

def get_nutrition(df, dish, portion):
    """TODO 2: return the nutrition of one dish for a portion size, as a dictionary.

    Steps:
      1. Find the row of the dish:      row = df[df["dish"] == dish].iloc[0]
      2. Get the multiplier:            factor = PORTION_FACTORS[portion]
      3. Multiply each nutrient by it:  calories, protein, carbs, fat  (round to 1 decimal)
      4. Return a dictionary like:
             {"calories": 490.0, "protein": 22.0, "carbs": 58.0, "fat": 17.0,
              "serving": "1 plate / 350g", "source": "...", "factor": 1.0}
         The website needs the keys: calories, protein, carbs, fat, serving, source
    """
    row = df[df["dish"] == dish].iloc[0]
    factor = PORTION_FACTORS[portion]
    result = {n: round(float(row[n]) * factor, 1) for n in NUTRIENTS}
    result["serving"] = row["serving"]
    result["source"] = row["source"]
    result["factor"] = factor
    return result


def compare(df, dish1, dish2, portion="Medium"):
    """TODO 3: compare two dishes and return a small table (DataFrame).

    Steps:
      1. a = get_nutrition(df, dish1, portion)
         b = get_nutrition(df, dish2, portion)
      2. Build a DataFrame with the dish names as columns and 4 rows in THIS order:
             Calories (kcal), Protein (g), Carbs (g), Fat (g)
         Example:
             pd.DataFrame({dish1: [...4 numbers...], dish2: [...4 numbers...]},
                          index=["Calories (kcal)", "Protein (g)", "Carbs (g)", "Fat (g)"])
      3. Return it
    """
    a = get_nutrition(df, dish1, portion)
    b = get_nutrition(df, dish2, portion)
    return pd.DataFrame(
        {
            dish1: [a["calories"], a["protein"], a["carbs"], a["fat"]],
            dish2: [b["calories"], b["protein"], b["carbs"], b["fat"]],
        },
        index=["Calories (kcal)", "Protein (g)", "Carbs (g)", "Fat (g)"],
    )


if __name__ == "__main__":
    # Quick test: run  python backend.py  in the terminal.
    data = load_data()
    print(data.head() if data is not None else "load_data() is not finished yet")
    if data is not None:
        first = data["dish"].iloc[0]
        print(get_nutrition(data, first, "Medium"))
        print(compare(data, data["dish"].iloc[0], data["dish"].iloc[1]))
