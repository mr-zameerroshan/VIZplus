# #prototype

# ## data ##
# # import scipy.stats as sts

# # dist_U = sts.Uniform(a=2,b=200)#a:lb,b:ub
# # dist_N = sts.Normal(mu=10,sigma=2)
# class mann_whitneyuu:
#     import numpy as np
#     import matplotlib.pyplot as plt
#     axs,fig = plt.subplot_mosaic("""AB 
#                                     CD""")

#     def __init__(self):
#         pass
    
#     #dynamically setting lb,ub for dists
#     def data(self,lb,ub):
#      return mann_whitneyuu.np.linspace(lb,ub,200)

#     ## sampling ##
#     def samplin(self):
#      mann_whitneyuu.np.random.choice(self.data,67,replace=False)

#     def histf(ax,series,co,opc):
#        ax.hist(series,color=co,alpha=opc)

#     def plot(self,lb_A,ub_A,lb_B,ub_B):
        
#        data_A = self.data(lb_A,ub_A)
#        data_B = self.data(lb_B,ub_B)

#        #ax - A , hists + kde - og data
#        self.histf(mann_whitneyuu.axs["A"],data_A,"red",.4)
#        self.histf(mann_whitneyuu.axs["B"],data_B,"blue",.2)
       
#        #ax - B , hist + kde - u_dist(shuffled ranks)
#        import pandas as pd

#        df  =  pd.DataFrame({
#                "data_combnd" : mann_whitneyuu.np.concatenate((data_A,data_B)),
#                "group"       : pd.Categorical(["A"]*len(data_A) + ["B"]*len(data_A))
#                           })

#        df = df.sort_values(by ="data_combnd").reset_index(drop=True)



import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.stats as sts
from matplotlib.widgets import Slider, TextBox


def histf(ax, series, color, opacity):
    ax.hist(series, bins=30, color=color, alpha=opacity)


def updt_df(df_a, df_b, sample_size=67):
    distribution_a = sts.t(df=df_a)
    distribution_b = sts.t(df=df_b)

    data_a = distribution_a.rvs(size=sample_size)
    data_b = distribution_b.rvs(size=sample_size)

    df = pd.DataFrame({
        "data_combnd": np.concatenate((data_a, data_b)),
        "group": pd.Categorical(
            ["A"] * len(data_a) + ["B"] * len(data_b)
        ),
    })
    df["ranks"] = df["data_combnd"].rank(method="average")
    return df, len(data_a)


def updt_hst(df_a, df_b, iters):
    df, group_a_size = updt_df(df_a, df_b)
    ranks = df["ranks"].to_numpy()

    u_a_values = np.empty(iters)
    u_b_values = np.empty(iters)

    for i in range(iters):
        shuffled = np.random.permutation(ranks)
        rank_sum_a = np.sum(shuffled[:group_a_size])
        rank_sum_b = np.sum(shuffled[group_a_size:])

        u_a_values[i] = rank_sum_a - group_a_size * (group_a_size + 1) / 2
        u_b_values[i] = rank_sum_b - len(ranks[group_a_size:]) * (
            len(ranks[group_a_size:]) + 1
        ) / 2

    plottin(u_a_values, u_b_values)


def plottin(u_a_values, u_b_values):
    ax_a.clear()
    ax_b.clear()
    histf(ax_a, u_a_values, "red", 0.4)
    histf(ax_b, u_b_values, "blue", 0.4)
    ax_a.set_title("U statistic for group A")
    ax_b.set_title("U statistic for group B")
    fig.canvas.draw_idle()


fig, (ax_a, ax_b) = plt.subplots(1, 2)
plt.subplots_adjust(bottom=0.28)

ax_slider_a = plt.axes([0.25, 0.16, 0.65, 0.03])
ax_slider_b = plt.axes([0.25, 0.11, 0.65, 0.03])
ax_textbox = plt.axes([0.25, 0.06, 0.65, 0.03])

slider_a = Slider(ax_slider_a, "df_A", 2, 12, valinit=2, valstep=1)
slider_b = Slider(ax_slider_b, "df_B", 2, 12, valinit=2, valstep=1)
text_box = TextBox(ax_textbox, "iterations", initial="100")


def update(_=None):
    try:
        iterations = int(text_box.text)
        if iterations < 1:
            raise ValueError
        updt_hst(slider_a.val, slider_b.val, iterations)
    except ValueError:
        pass


slider_a.on_changed(update)
slider_b.on_changed(update)
text_box.on_submit(update)

update()
plt.show()
     



        


