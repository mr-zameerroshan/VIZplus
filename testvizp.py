# class sup_par:
#     def __init__(self,*args):
#         self.args = args

    
#     class child_1:

#         def whtvr(self):
#           #print(type(self.args))
#           for arg in self.args:
#             print(arg)
# n = 10
# y = 20

# obj = sup_par(n,y)

# objnstd = obj.child_1()

# objnstd.whtvr()
import numpy as np

a  = np.linspace(2,4,4)
b  = np.linspace(5,10,4)

print(np.concatenate((a,b)))

import pandas as pd

df  =  pd.DataFrame({
               "data_combnd" : np.concatenate((a,b)),
               "group"       : pd.Categorical(["A"]*len(a) + ["B"]*len(b))
                })

