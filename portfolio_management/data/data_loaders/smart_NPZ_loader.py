import numpy as np
import pandas as pd

class SmartNPZLoader:

    def __init__(self, fillna_zero: bool = True, fill_value: float = 0.0) -> None:
        """Initialize the loader with options to fill NaN returns."""
        self.fillna_zero = bool(fillna_zero)
        self.fill_value = float(fill_value)


    def load_returns(self, npz_path: str) -> pd.DataFrame:
        """Load long-form returns from an NPZ created from a pandas DataFrame.
        The NPZ is expected to contain at least three arrays: one for dates, one for asset IDs,
        and one for returns. The function reconstructs a DataFrame with columns ['Date', 'AssetID', 'return'].
        TODO: detect fields based on dtype and shape to make it smarter for this implementation.
        """

        # TODO: detect fields based on dtype and shape        
        with np.load(npz_path, allow_pickle=True) as data:

            keys = list(data.keys())
            blocks = [k for k in keys if k.startswith('__blocks_')]
            if len(blocks) >= 3:

                date_block = data[blocks[0]]
                asset_block = data[blocks[1]]
                value_block = data[blocks[2]]

                dates = date_block.ravel()
                assets = asset_block.ravel()
                values = value_block.ravel()
                df = pd.DataFrame({'Date': dates, 'AssetID': assets, 'return': values})
                df['Date'] = pd.to_datetime(df['Date'])
                # df = df.rename(columns={'1day_return0': 'return'})

                if self.fill_nan_returns:
                    df['return'] = df['return'].fillna(self.fill_value)
                return df
            else:
                # throwing error if layout is unrecognized
                raise ValueError(f'unrecognized npz layout, keys: {keys}')


    def load_pivoted_returns(self, npz_path: str) -> pd.DataFrame:
        """Pivot long-form returns to a wide DataFrame with Date index and AssetID columns.
            This will allow for easier analysis of returns per asset time series.
        """
        df = self.load_returns(npz_path)
        df = df.rename(columns={'return': 'return'})
        wide = df.pivot_table(index='Date', columns='AssetID', values='return')
        wide = wide.sort_index()
        return wide