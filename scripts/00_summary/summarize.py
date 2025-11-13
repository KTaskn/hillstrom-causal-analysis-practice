from scripts.utils.loader import load

if __name__ == "__main__":
    df = load()
    print(df.head())