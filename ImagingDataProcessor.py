import pandas as pd
import numpy as np


class ImagingDataProcessor:
    """Load an imaging-results CSV and produce a log-transformed DataFrame.

    The CSV is read once at construction time. Calling :meth:`get_data_frame`
    applies an optional log transform to the selected measurement columns and
    appends row-wise mean and standard-error columns. The processed result can
    then be written back to disk with :meth:`save_df`.

    Dependencies:
        pandas: Used to read the CSV and hold the data as a DataFrame.
        numpy: Used for the log10 / natural-log transforms and NaN handling.

    Attributes:
        input_file: Path to the source CSV file.
        selected_col: Names of the numeric columns to transform and summarize.
        df_original: The raw DataFrame as read from ``input_file``, with ``'NA'``
            parsed as ``np.nan``.
        df_processed: The most recently processed DataFrame, or ``None`` if
            :meth:`get_data_frame` has not been called yet.
        index: Whether :meth:`save_df` writes the DataFrame index to the CSV.
            Defaults to ``True`` and is updated whenever ``index`` is passed
            explicitly to :meth:`save_df`.
        out_file: Path of the most recently saved CSV, set by :meth:`save_df`.

    Example:
        >>> processor = ImagingDataProcessor("results.csv", ["rep1", "rep2", "rep3"])
        >>> df = processor.get_data_frame(log10=True)
        >>> df[["mean_log10", "sem_log10"]].head()
        >>> proc.save_df("log10_results", index=False)
        'log10_results.csv'
    """

    def __init__(self, input_file: str, selected_col: list) -> None:
        self.input_file = input_file
        self.df_original = pd.read_csv(self.input_file).replace('NA', np.nan)
        self.selected_col = selected_col
        self.df_processed = None
        self.index = True

    def get_data_frame(self, log10: bool = True, log: bool = False) -> pd.DataFrame:
        """Return a copy of the data with transformed columns and summary stats.

        The selected columns are cast to float, optionally log-transformed, and
        then summarized row-wise. Two new columns are added, named
        ``mean_<suffix>`` and ``sem_<suffix>`` where ``<suffix>`` is
        ``'log10'``, ``'log'``, or ``'raw'`` depending on the transform used.

        Args:
            log10: If True, apply a base-10 logarithm to the selected columns.
            log: If True, apply a natural logarithm to the selected columns.

        Returns:
            A new DataFrame with transformed measurement columns plus the
            row-wise mean and standard error of the mean. The result is also
            stored in ``self.df_processed``.

        Raises:
            ValueError: If both ``log10`` and ``log`` are True.

        Note:
            Zero or negative values produce ``-inf`` or ``NaN`` after a log
            transform, and these propagate into the mean and SEM columns.
        """

        if log10 and log:
            raise ValueError('Choose either log10 or log.')

        df = self.df_original.copy()
        df[self.selected_col] = df[self.selected_col].astype(float)
        
        if log10:
            df[self.selected_col] = np.log10(df[self.selected_col])
            suffix = 'log10'
        elif log:
            df[self.selected_col] = np.log([self.selected_col])
            suffix = 'log'
        else:
            suffix = 'raw'

        df[f'mean_{suffix}'] = df[self.selected_col].mean(axis=1)
        df[f'sem_{suffix}'] = df[self.selected_col].sem(axis=1)

        self.df_processed = df

        return df

    def save_df(self, out_file: str = 'processed_data_frame.csv', index: bool | None = None) -> str:
        self.index = index
        if self.df_processed is None:
            raise RuntimeError('Call get_data_frame() to generate processed data frame before saving.')
        
        if not out_file.endswith('.csv'):
            out_file += '.csv'

        self.df_processed.to_csv(out_file, index=self.index)
        self.out_file = out_file
        return out_file

    def __str__(self):
        """Return a printable view of the processed data, or the raw data if unprocessed."""
        df = self.df_processed if self.df_processed is not None else self.df_original
        return f'{df}'

    def __repr__(self):
        """Return a constructor-style representation of the processor."""
        return f'ImagingDataProcessor({self.input_file!r}, {self.selected_col!r})'


if __name__ == '__main__':
# an usage example
    data_processor = ImagingDataProcessor(
    input_file='data.csv',
    selected_col = ['col_M01', 'col_M02', 'col_M03']
    )

    df_log10 = data_processor.get_data_frame()

    data_processor.save_df(
        out_file = 'processed_file'
    )