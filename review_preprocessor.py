import pandas as pd

def preprocess_reviews(file):
    if file.name.endswith(".csv"):
        df = pd.read_csv(file)
    else:
        df = pd.DataFrame({"comment": file.getvalue().decode("utf-8").splitlines()})

    df.columns = df.columns.str.lower()

    if 'comment' not in df.columns:
        raise ValueError("File must contain a 'comment' column")

    df['comment'] = df['comment'].astype(str)

    if 'rating' in df.columns:
        df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    return df