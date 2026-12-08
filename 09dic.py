# -*- coding: utf-8 -*-
"""
Created on Tue Dec  9 13:48:14 2025

@author: lopif
"""
import os
os.chdir(r"C:\Users\lopif\OneDrive\Documenti\AoC25")
import pandas as pd
from tqdm import tqdm
with open('09.txt', 'r') as file:
    data = file.read()
import numpy as np
lines=np.array([[float(c) for c in i.split(',') if len(c)>0] for i in data.split('\n')])


dim=np.shape(lines)

maxsize=0
for i in range(dim[0]):
    for j in range(i,dim[0]):
        size=(abs(lines[i,0]-lines[j,0])+1)*(abs(lines[i,1]-lines[j,1])+1)
        if size>maxsize:
            maxsize=size
#%%

import networkx as nx

import matplotlib.pyplot as plt


plt.plot(lines[:,0],lines[:,1])
plt.xlim(below[233,0]-500,below[233,0])
plt.ylim(below[3,1],below[233,1])

plt.show()
#%%

maxsize=0
for i in range(252,496):
    for j in range(i,496):
        size=(abs(lines[i,0]-lines[j,0])+1)*(abs(lines[i,1]-lines[j,1])+1)
        if 
        if size>maxsize:
            maxsize=size

#%%

below=lines[lines[:,1]<=48623]
above=lines[lines[:,1]>=50137]
#%%

dim=np.shape(below)

maxsize=0
for i in range(dim[0]):
    for j in range(i,dim[0]):
        x=sorted([below[i,0],below[j,0]])
        y=sorted([below[i,1],below[j,1]])
        count=1
        for k in range(dim[0]):
            a=below[k,0]>x[0] and  below[k,0]<x[1]
            b=below[k,1]>y[0] and  below[k,1]<y[1]
            if a and b:
                count=0
        size=(abs(below[i,0]-below[j,0])+1)*(abs(below[i,1]-below[j,1])+1)
        if size>maxsize and count:
            maxsize=size
            print(i,j,count)


dim=np.shape(above)

for i in range(dim[0]):
    for j in range(i,dim[0]):
        x=sorted([above[i,0],above[j,0]])
        y=sorted([above[i,1],above[j,1]])
        count=1
        for k in range(dim[0]):
            a=above[k,0]>x[0] and  above[k,0]<x[1]
            b=above[k,1]>y[0] and  above[k,1]<y[1]
            if a and b:
                count=0
        size=(abs(above[i,0]-above[j,0])+1)*(abs(above[i,1]-above[j,1])+1)
        if size>maxsize and count:
            maxsize=size
            print(i,j,count)
