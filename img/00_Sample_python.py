import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from pathlib import Path

plt.rcParams['text.usetex'] = True
plt.rc('font', family='serif', serif='Computer Modern')
plt.rcParams["figure.figsize"] = (3.5, 2)
plt.rcParams.update({'font.size': 8})
plt.rcParams['axes.grid'] = True

np.random.seed(19680801)
N = 50
x = np.random.rand(N)
y = np.random.rand(N)
colors = np.random.rand(N)
area = (30 * np.random.rand(N))**2  # 0 to 15 point radii

plt.scatter(x, y, s=area, c=colors, alpha=0.5)

plt.title("Title")
plt.xlabel("XLabel")
plt.ylabel("YLabel")

plt.tight_layout()
# plt.show()
namePdf = Path(__file__).with_suffix('.pdf')

plt.savefig(namePdf)
