# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 10:01:39 2025

@author: lopif
"""

import os

os.chdir(r"C:\Users\lopif\OneDrive\Documenti\AoC25")
import pandas as pd
from tqdm import tqdm
with open('06.txt', 'r') as file:
    data = file.read()

lines=[[c for c in i.split(' ') if len(c)>0] for i in data.split('\n')]


frame=pd.DataFrame(lines)
#%%

ope=frame.iloc[-1,:]
nums=frame.iloc[:-1,:].astype(float)
#%%

tot=0

for i in nums.columns:
    if ope[i]=='+':
        tot+=nums[i].sum()
        print(nums[i])
    elif ope[i]=='*':
        tot+=nums[i].product()
    else:
        print('?')
        
        #%%
        
lines=[[c for c in i] for i in data.split('\n')]
frame=pd.DataFrame(lines)

splits=[i for i in frame.columns if ''.join(frame[i]).count(' ')==5]

splits.append(len(frame.columns))

[' '.join(frame[i]) for i in frame.columns]
#%%

tot=0


for k, l in enumerate(splits[:-1]):
    prob=frame.iloc[:,l+1:splits[k+1]]
    nums=pd.Series([float(''.join(prob.loc[:3,i])) for i in prob.columns])
    if prob.iloc[-1,0]=='+':
        tot+=nums.sum()
        print(nums)
    elif prob.iloc[-1,0]=='*':
        tot+=nums.product()
        print(nums)

    else:
        print('?')

prob=frame.iloc[:,:splits[0]]
nums=pd.Series([float(''.join(prob.loc[:3,i])) for i in prob.columns])
if prob.iloc[-1,0]=='+':
    tot+=nums.sum()
    print(nums)
elif prob.iloc[-1,0]=='*':
    tot+=nums.product()
else:
    print('?')
