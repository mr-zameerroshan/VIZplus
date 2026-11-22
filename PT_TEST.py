import numpy as np
import pandas as pd

randd = np.random.randint(12,25,(200,2))

df = pd.DataFrame({"b_exm":randd[:,0],
                   "a_exm":randd[:,1]}
                  )


df["diff"]= df["a_exm"]-df["b_exm"]

import numpy as np

x = np.linspace(2,200,300)

class innit:
     def __init__(self,x,n,no_tvls):
          self.t_vals = np.array([])
          self.x = x
          self.m = np.mean(x)
          self.sqrtn = np.sqrt(n)
          
          for _ in range(no_tvls):
           smpl = np.random.choice(x,n)
           self.t(np.mean(smpl),np.std(smpl,ddof=1))

          self.plott()

     @classmethod
     def sm_passr(cls,x,n,no_tvls):
         cls(x,n,no_tvls)
        
     def t(self, sm, sd):
       denominator = sd / self.sqrtn

       if denominator == 0 or not np.isfinite(denominator):
        self.t_vals = np.append(self.t_vals, np.nan)
        return

       t_value = (sm - self.m) / denominator

       self.t_vals = np.append(self.t_vals, t_value)

     def plott(self):
       ax.clear()
       print("t_vals:", self.t_vals)
       print("Shape:", np.shape(self.t_vals))
       print("NaN:", np.isnan(self.t_vals).sum())
       print("Finite:", np.isfinite(self.t_vals).sum())
       print("Min:", np.nanmin(self.t_vals))
       print("Max:", np.nanmax(self.t_vals))
       ax.hist(self.t_vals,bins=30,edgecolor="black",density=True)

from matplotlib.widgets import Slider,TextBox
import matplotlib.pyplot as plt


fig,ax = plt.subplots()

plt.subplots_adjust(bottom=0.2)

axs = plt.axes([0.2, 0.08, 0.6, 0.04])
axt = plt.axes([0.2, 0.9, 0.6, 0.04])

slider = Slider(
               ax=axs,
               label="no.of t-vals",
               valmin=20,
               valmax=10000,
               valinit=2000,
               valstep=100
)

textbox = TextBox(
                ax = axt,
                label="sample size - n(df=n-1)",
                initial=75
)

innit.sm_passr(df["diff"],25,1000)

def slider_update(val):

    innit.sm_passr(
        df["diff"],
        no_tvls=int(slider.val),
        n=int(textbox.text)
        )

    fig.canvas.draw_idle()



def submit_text(Text):
#    if int(Text) <= 4000:
    try:
      innit.sm_passr(
              df["diff"],
              no_tvls=int(slider.val),
              n=int(Text)
              )
   
    except ValueError:
                fig.text("invalid entry please enter a valid number")
#    else:
#        print("please enter a smaller number")

slider.on_changed(slider_update)
textbox.on_submit(submit_text)


plt.show()
