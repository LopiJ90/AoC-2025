# -*- coding: utf-8 -*-
"""
Created on Thu Dec  4 11:06:38 2025

@author: lopif
"""

import os

os.chdir(r"C:\Users\hp\Documents\AoC2025")
import pandas as pd
from tqdm import tqdm
with open('04r.txt', 'r') as file:
    data = file.read()

lines=[[c for c in i] for i in data.split('\n')]

import numpy as np

grid=np.array(lines)
grid[np.where(grid=='@')]=1
grid[np.where(grid=='.')]=0
grid=grid.astype(int)

import copy
#%%


dim=grid.shape
count=0
for i in range(dim[0]):
    for j in range(dim[1]):
        if grid[i,j]!=1:
            pass
        else:
            rolls=0
            minx=max(i-1,0)
            miny=max(j-1,0)
            maxx=min(i+2,dim[0])
            maxy=min(j+2,dim[1])
            rolls=grid[minx:maxx,miny:maxy].sum()
            print(i,j,rolls)

            if rolls<5:
                count=count+1
                print(grid[minx:maxx,miny:maxy])

#%%
dim=grid.shape
orig=copy.deepcopy(grid)
tot=grid.sum()
removed=-1
while removed !=0:
    removed=0
    new=copy.deepcopy(grid)
    for i in range(dim[0]):
        for j in range(dim[1]):
            if grid[i,j]!=1:
                pass
            else:
                rolls=0
                minx=max(i-1,0)
                miny=max(j-1,0)
                maxx=min(i+2,dim[0])
                maxy=min(j+2,dim[1])
                rolls=grid[minx:maxx,miny:maxy].sum()
                print(i,j,rolls)
    
                if rolls<5:
                    removed=removed+1
                    new[i,j]=0
                    print(grid[minx:maxx,miny:maxy])
    grid=new
    
#%%

tot-grid.sum()
