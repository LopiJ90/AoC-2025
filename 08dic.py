# -*- coding: utf-8 -*-
"""
Created on Mon Dec  8 13:51:28 2025

@author: lopif
"""

import os

os.chdir(r"C:\Users\lopif\OneDrive\Documenti\AoC25")
import pandas as pd
from tqdm import tqdm
with open('08.txt', 'r') as file:
    data = file.read()
import numpy as np
lines=np.array([[float(c) for c in i.split(',') if len(c)>0] for i in data.split('\n')])


from scipy import spatial as sp
import networkx as nx
#%%
k=np.shape(lines)[0]


net=nx.empty_graph(k)
distmat=sp.distance_matrix(lines,lines)
distmax=np.max(distmat)
distmat+=np.identity(k)*distmax

edges=0
links=1000
while edges<links:

    
    to_link=np.where(distmat==np.min(distmat))
    distmat[to_link]=distmax
    edges+=1

    try:
        nx.shortest_path_length(net,to_link[0][0],to_link[1][0])
    except:
        net.add_edge(to_link[0][0],to_link[1][0])



comps=list(nx.connected_components(net))
comps.sort(key=lambda x:[len(x)],  reverse=True)

print(len(comps[0])*len(comps[1])*len(comps[2]))
#%%

#%%

k=np.shape(lines)[0]


net=nx.empty_graph(k)
distmat=sp.distance_matrix(lines,lines)
distmax=np.max(distmat)
distmat+=np.identity(k)*distmax

edges=0
links=1000
comps=list(nx.connected_components(net))

while len(comps)>1:

    
    to_link=np.where(distmat==np.min(distmat))
    distmat[to_link]=distmax
    try:
        nx.shortest_path_length(net,to_link[0][0],to_link[1][0])
    except:
        net.add_edge(to_link[0][0],to_link[1][0])
        edges+=1
        comps=list(nx.connected_components(net))


final=to_link[0][0],to_link[1][0]

res=lines[final,0]
res[0]*res[1]
