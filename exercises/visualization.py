"""Çevrimdışı ve tekrarlanabilir görselleştirme örnekleri."""
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def gallery(directory):
    """Yedi grafik üret; figürleri kapat ve yolları döndür."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)
    x = np.arange(1, 10)
    frame = pd.DataFrame({'x': x, 'square': x ** 2, 'sin': np.sin(x)})
    figures = {}
    for kind in ['line', 'bar', 'histogram', 'scatter', 'box', 'correlation', 'heatmap']:
        fig, ax = plt.subplots(figsize=(6, 4), layout='constrained')
        if kind == 'line':
            for values, label in [(np.sin(x), 'sin(x)'), (np.cos(x), 'cos(x)'), (x ** 2, 'x²')]:
                ax.plot(x, values, marker='o', label=label)
            ax.legend()
            ax.set(xlabel='x', ylabel='Fonksiyon değeri')
        elif kind == 'bar':
            ax.bar(['A', 'B', 'C'], [12, 18, 9])
            ax.set(xlabel='Kategori', ylabel='Frekans')
        elif kind == 'histogram':
            ax.hist(rng.integers(1, 75, 100), bins=np.arange(0, 81, 10), edgecolor='white')
            ax.set(xlabel='Yaş (sentetik)', ylabel='Frekans')
        elif kind == 'scatter':
            sns.scatterplot(data=frame, x='x', y='square', ax=ax)
        elif kind == 'box':
            sns.boxplot(data=frame[['x', 'square']], ax=ax)
            ax.set_ylabel('Değer')
        elif kind == 'correlation':
            image = ax.matshow(frame.corr(), vmin=-1, vmax=1, cmap='coolwarm')
            ax.set_xticks(range(3), frame.columns)
            ax.set_yticks(range(3), frame.columns)
            fig.colorbar(image, ax=ax, label='Pearson r')
        else:
            sns.heatmap(frame.corr(), annot=True, vmin=-1, vmax=1, cmap='coolwarm', ax=ax)
        ax.set_title(kind)
        path = directory / f'{kind}.png'
        fig.savefig(path, dpi=120)
        plt.close(fig)
        figures[kind] = path
    return figures, frame.corr()
