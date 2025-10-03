import pandas as pd
import static_frame as sf

class DefaultNPZLoader:

    def __init__(self, fill_nan_returns: bool = True, fill_value: float = 0.0) -> None:
        
        self.fill_nan_returns = bool(fill_nan_returns)
        self.fill_value = float(fill_value)


    def load_returns(self, npz_path: str) -> pd.DataFrame:
        
        df = sf.Frame.from_npz(npz_path).to_pandas() # lossing precision on onverting return from flot64
        df = df.rename(columns={'1day_return': 'return'})
        df['Date'] = pd.to_datetime(df['Date'])
        if self.fill_nan_returns:
            df['return'] = df['return'].fillna(self.fill_value)
        return df


    def load_pivoted_returns(self, npz_path: str) -> pd.DataFrame:

        df = self.load_returns(npz_path)        
        wide = df.pivot_table(index='Date', columns='AssetID', values='return')
        wide = wide.sort_index()
        return wide
