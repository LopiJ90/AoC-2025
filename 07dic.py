# -*- coding: utf-8 -*-
"""
Created on Sun Dec  7 10:55:35 2025

@author: lopif
"""
import os

os.chdir(r"C:\Users\lopif\OneDrive\Documenti\AoC25")
import pandas as pd
from tqdm import tqdm
with open('07.txt', 'r') as file:
    data = file.read()
import numpy as np

#%%


#%%

grid[np.where(grid=='@')]=1
grid[np.where(grid=='.')]=0
#%%
grid=np.array([[c for c in i] for i in data.split('\n')])

grid[np.where(grid=='S')]='|'


#%%
grid=np.array([[c for c in i] for i in data.split('\n')])


start=np.where(grid=='S')

start=(start[0][0],start[1][0])
grid[np.where(grid=='S')]='|'

sides=np.shape(grid)
split=0
for i in range(sides[0]):
    for j in range(sides[1]):
        if grid[i-1,j]=='|':
            if grid[i,j]=='.':
                grid[i,j]='|'
            if grid[i,j]=='^':
                grid[i,j]='@'
    for j in range(sides[1]):
        if grid[i,j]=='@':
            split+=1
            try: 
                grid[i,j-1]='|'
            except:
                pass
            try: 
                grid[i,j+1]='|'
            except:
                pass
            
#%%

len(np.where(grid[-1,:]=='|')[0])
#%%

import networkx as nx
sides=np.shape(grid)

net=nx.grid_2d_graph(sides[0],sides[1],create_using=nx.DiGraph)


net_start=nx.create_empty_copy(net)
#%%
step=8

for i in range(step):
    for j in range(sides[1]):
        if grid[i,j]=='|':
            net_start.add_edge((i,j),(i+1,j))
        if grid[i,j]=='@':
            net_start.add_edge((i,j),(i,j-1))
            net_start.add_edge((i,j),(i,j+1))
#%%

A=list(nx.weakly_connected_components(net_start))
#%%
depth=0
step=20
oldpaths=np.identity(sides[1])

while depth<sides[0]:
    net_start=nx.create_empty_copy(net)
    upto=min(depth+step,sides[0])
    net_start=nx.create_empty_copy(net)

    for i in range(depth,upto):
        for j in range(sides[1]):
            if grid[i,j]=='|':
                net_start.add_edge((i,j),(i+1,j))
            if grid[i,j]=='@':
                net_start.add_edge((i,j),(i,j-1))
                net_start.add_edge((i,j),(i,j+1))

    paths=np.zeros((sides[1],sides[1]))
    for k in tqdm(range(sides[1])):
        for j in range(sides[1]):
            paths[k,j]=len(list(nx.all_simple_paths(net_start,(depth,k),(upto-1,j),cutoff=sides[0]+sides[1])))
    print(paths)
    depth+=step
    oldpaths=np.matmul(oldpaths,paths)

oldpaths.sum()
    #print(j,list(nx.all_simple_paths(net_start,start,(sides[0]-1,j))))
#%%

A=list(nx.all_simple_paths(net_start,start,(i-1,j)))
