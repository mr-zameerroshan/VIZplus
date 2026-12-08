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
        

     def t(self,sm,sd):
       self.t_vals = np.append(self.t_vals,((sm-self.m)/(sd/self.sqrtn)))

     def plott(self):
       ax.clear()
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

innit.sm_passr(x,25,1000)

def slider_update(val):

    innit.sm_passr(
        x,
        no_tvls=int(slider.val),
        n=int(textbox.text)
        )

    fig.canvas.draw_idle()



def submit_text(Text):
#    if int(Text) <= 4000:
    try:
      innit.sm_passr(
              x,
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