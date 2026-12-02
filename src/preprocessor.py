import pandas as pd


def load_and_prepare(path):
    df = pd.read_csv(path)
    df['pct_change_float'] = df['pct_change'].str.replace('%', '').astype(float)
    df['signal'] = df['pct_change_float'].apply(lambda x: 1 if x>0 else -1)

    df.drop(columns=['Symbol', 'Percent Change', 'Turn Over', 'Volume'], inplace=True)
    df['Date'] = pd.to_datetime(df['Date'])
    return df