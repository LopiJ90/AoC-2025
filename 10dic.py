# -*- coding: utf-8 -*-
"""
Created on Wed Dec 10 11:45:23 2025

@author: lopif
"""

import os

os.chdir(r"C:\Users\lopif\OneDrive\Documenti\AoC25")
import pandas as pd
from tqdm import tqdm
with open('10.txt', 'r') as file:
    data = file.read()
import numpy as np
from itertools import chain, combinations

lines=[[c for c in i.split(' ') if len(c)>0] for i in data.split('\n')]
#%%

configs=[np.array(list(i[0][1:-1].replace('.','0').replace('#','1'))).astype(float) for i in lines]

switch=[[[int(n) for n in st[1:-1].split(",")] for st in li[1:-1]] for li in lines]

jlt=[[float(n) for n in li[-1][1:-1].split(",")] for li in lines]

#%%
count=0
for i,l in enumerate(configs):
    for k in range(1,len(switch[i])+1):
        found=0
        for swset in combinations(switch[i],k):
            lights=np.zeros(len(l))
            for s in swset:
                lights[s]+=1
            if np.array_equal(lights%2,l):
                #print(lights%2,l)

                count+=k
                found=1
                break
        if found:
            break
#%%

count=0
for i,l in enumerate(jlt):
    print(len(switch[i])-len(l))
#%%

count=0
long=0
for i,l in enumerate(jlt):
    conf=set()
    conf.add(tuple(np.zeros(len(l))))
    arrays=list()
    check=1
    k=0
    for sw in switch[i]:
        arr=np.zeros(len(l))
        arr[sw]=1
        arrays.append(arr)
    while check:
        k+=1
        new_conf=set()
        for cn in conf:
            for sw in arrays:
                sm=np.array(cn)+sw
                #print(sm)
                if np.prod(sm <=l):
                    new_conf.add(tuple(sm))
        print(i,k, len(new_conf))
        conf=new_conf
        if tuple(l) in new_conf:
            
            count+=k
            break
        if len(new_conf)>10000:
            long+=1
            break
#%%
count=0
long=0
for i,l in enumerate(jlt):
    conf=set()
    conf.add(tuple(np.zeros(len(l))))
    arrays=list()
    check=1
    k=0
    for sw in switch[i]:
        arr=np.zeros(len(l))
        arr[sw]=1
        arrays.append(arr)
    
    while check:
        k+=1
        new_conf=set()
        for cn in conf:
            for sw in arrays:
                sm=np.array(cn)+sw
                #print(sm)
                if np.prod(sm <=l):
                    new_conf.add(tuple(sm))
        print(i,k, len(new_conf))
        conf=new_conf
        if tuple(l) in new_conf:
            
            count+=k
            break
        if len(new_conf)>10000:
            long+=1
            break
#%%

