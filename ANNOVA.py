import seaborn as sns 
import numpy as np

df = sns.load_dataset("penguins").dropna()

mns = df.groupby("species")["body_mass_g"].mean().to_numpy()

# #mns = df["body_mass_g"].groupby(df["species"]).mean().to_numpy()

g_mn = df["body_mass_g"].mean()

mns = np.append(mns,g_mn)

import matplotlib.pyplot as plt

from matplotlib.colors import ListedColormap

cmap = ListedColormap(["#D62828", "#7B3F00", "#F08080"])

species = df["species"].astype("category")


plt.scatter(df["species"],df["body_mass_g"],c = species.cat.codes,cmap=cmap)

tks =  np.asarray(plt.gca().get_xticks())
xrng = np.asarray(plt.gca().get_xlim())

hlrng = np.array([tks-.23 ,tks+.23]).T

hlrng = np.vstack([hlrng,xrng])

plt.hlines(mns,xmin=hlrng[:,0],xmax=hlrng[:,1],linestyles="--",colors=["black"]*(hlrng.shape[0]-1)+["red"],label=[["group mean"]*(hlrng.shape[0]-1)+["grand mean"]])#np.repeat("black",hlrng.shape[0]-1).astype(list).append("red"))

# print(hlrng.shape)

ax = plt.gca()

for i, (y, (_, xmax)) in enumerate(zip(mns, hlrng)):
    ax.text(
        xmax+0.02, y,
        f"Grand mean(x){g_mn}" if i == len(mns)-1 else f"x{np.unique_values(df['species'])[i][0].lower()}{f"({str(round(mns[i],2))})"}",
        ha="left",
        va="center",
        color="red" if i == len(mns)-1 else "black"
    )

ax.set_xlim(xrng[0]-0.56,xrng[1]+0.56)

plt.show()

# print(df["species"])

# print(mns)

