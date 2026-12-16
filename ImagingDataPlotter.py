import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure


class ImagingDataPlotter:
    def __init__(self, df: pd.DataFrame, selected_column: list):
        self.df = df if isinstance(df, pd.DataFrame) else pd.read_csv(df)
        self.selected_column = selected_column
        self.title = None
        self.xlabel = None
        self.ylabel = None
        self.grid = None
        self.grid_ls = None
        self.legend = None
        self.legend_title = None
        self.out_file = None
        self.dpi = None
        self.bbox_inches = None
        self.fmt = None # for errorbar plots
        self.color = None # for errorbar plots
        self.ecolor = None # for errorbar plots
        self.elinewidth = None # for errorbar plots
        self.capsize = None # for errorbar plots
        self.label = None # for errorbar plots

    def get_figure(self, fig_size: tuple = (10, 6)) -> plt.figure:
        self.figure = plt.figure(figsize=fig_size)
        return self.figure

    def get_plot_scatter(self):
        pass

    def get_ave_err_plot(self):
        pass

    def plt_modify(
        self,
        title: str,
        xlabel: str,
        ylabel: str,
        grid: bool = True,
        grid_ls: str = '--',
        legend: bool = True,
        legend_title: str | None = None,
    ):
    
        self.title = title
        self.xlabel = xlabel
        self.ylabel = ylabel
        self.grid_ls = grid_ls
        self.legend_title = legend_title
        self.grid = grid
        self.legend = legend

        plt.title(title)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(grid, ls=grid_ls)
        if legend:
            plt.legend(title=legend_title)

        return self.figure

    def show_plot(self):
        try:
            self.figure.show()
        except AttributeError:
            plt.show()

    def save_fig(self, out_file: str, dpi: int = 300, bbox_inches: str = 'tight'):
        self.out_file = out_file
        self.dpi = dpi
        self.bbox_inches = bbox_inches
        self.figure.savefig(self.out_file, dpi=self.dpi, bbox_inches=self.bbox_inches)

        def __str__(self):
            cols = ','.join(self.selected_column)
            status = 'figure created' if self.figure is not None else 'Figure not generated yet'

            return(
                f'{type(self).__name__}: {len(self.df)} rows, '
                f'plotting[{cols}] ({status})'
            )

    def __repr__(self):
        return(
            f'{type(self).__name__}('
            f'df=<DataFrame {self.df.shape[0]}x{self.df.shape[1]}>, '
            f'selected_column={self.selected_column!r})')

class IndividualPlotter(ImagingDataPlotter):
    def get_figure(self, fig_size: tuple = (10, 6)) -> plt.figure:
        super().get_figure(fig_size)
        return self.figure

    def get_plot_scatter(self):
        time_col = [col for col in self.selected_column if 'time' in col.lower()]
        if not time_col:
            raise ValueError('Cannot find time column in selected columns.')
        
        x_col = time_col[0]
        x = self.df[x_col]

        lines, scatters = [], []
        for col in [c for c in self.selected_column if c != x_col]:
            y = self.df[col].values

            lines.extend(plt.plot(x, y, label=col))
            scatters.append(plt.scatter(x, y))

        return lines, scatters

    def plt_modify(
        self,
        title: str,
        xlabel: str,
        ylabel: str,
        grid: bool = True,
        grid_ls: str = '--',
        legend: bool = True,
        legend_title: str | None = None):

        super().plt_modify(
        title, xlabel, ylabel,
        grid=grid, grid_ls=grid_ls,
        legend=legend, legend_title=legend_title
    )

        return self.figure

    def show_plot(self):
        super().show_plot()

    def save_fig(self, out_file: str, dpi: int = 300, bbox_inches: str = 'tight'):
        super().save_fig(out_file, dpi=dpi, bbox_inches=bbox_inches)

    def __str__(self):
        super().__str__()

    def __repr__(self):
        super().__repr__()
    

class AvgErrPlotter(ImagingDataPlotter):
    def get_figure(self, fig_size: tuple = (10, 6)) -> plt.figure:
        super().get_figure(fig_size)
        return self.figure

    def get_ave_err_plot(self, fmt='-o', color='#1f77b4', ecolor='#aed6f1', elinewidth=1.5, capsize=4, label='Mean ± SEM'):
        time_col = [col for col in self.selected_column if 'time' in col.lower()]
        if not time_col:
            raise ValueError('Cannot find time column in selected columns.')
        x_col = time_col[0]
        x = self.df[x_col]

        mean_col = [col for col in self.selected_column if 'mean' in col.lower()]
        if not mean_col:
            raise ValueError('Cannot find the mean column in selected columns')
        y_col = mean_col[0]
        y = self.df[y_col]

        err_col = [col for col in self.selected_column if 'sem' in col.lower()]
        if not err_col:
            raise ValueError('Cannot find standard error column in selected columns.')
        yerr_col = err_col[0]
        yerr = self.df[yerr_col]

        return plt.errorbar(
            x, y, yerr,
            fmt=fmt,
            color=color,
            ecolor=ecolor,
            elinewidth=elinewidth,
            capsize=capsize,
            label=label
        )

    def show_plot(self):
        super().show_plot()

    def save_fig(self, out_file: str, dpi: int = 300, bbox_inches: str = 'tight'):
        super().save_fig(out_file, dpi=dpi, bbox_inches=bbox_inches)

    def __str__(self):
        super().__str__()

    def __repr__(self):
        super().__repr__()


if __name__ == '__main__':
# examples

    plotter = IndividualPlotter(
    df='processed_data.csv',
    selected_column = ['time(min)', 'col_M01', 'col_M02', 'col_M03']
    )

    plotter.get_figure()
    plotter.get_plot_scatter()
    plotter.plt_modify(
        title='kinetic curves for each individual mice',
        xlabel='time(min)',
        ylabel='BLI_log10',
        legend_title='mice'

    )

    plotter.save_fig('individual_plots.png')
    plotter.show_plot()


    plotter = AvgErrPlotter(
    df='Processed_data.csv',
    selected_column = ['time(min)', 'mean_log10', 'sem_log10']
    )

    plotter.get_figure()
    plotter.get_ave_err_plot()
    plotter.plt_modify(
        title='Average kinetic curves (n = 3)',
        xlabel='time(min)',
        ylabel='Average_BLI_log10',
        legend=False

    )

    plotter.save_fig('average_plots.png')
    plotter.show_plot()