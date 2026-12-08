# -*- coding: utf-8 -*-
"""
Created on Fri Dec  5 18:53:23 2025

@author: lopif
"""

import os

os.chdir(r"C:\Users\lopif\OneDrive\Documenti\AoC25")
import pandas as pd
from tqdm import tqdm
with open('05.txt', 'r') as file:
    data = file.read()

intervals=[[int(j) for j in i.split('-')] for i in data.split('\n\n')[0].split('\n')]


numbers=[int(i) for i in data.split('\n\n')[1].split('\n')]

#%%

good=0

for i in numbers:
    for j in intervals:
        print(i,j,(int(i<j[0])+int(i<=j[1])))
        if (int(i<j[0])+int(i<=j[1]))==1:
            
            good+=1
            break
#%%
for i in intervals:
    print(i[1]==i[0])

#%%
done=-1

while done!=0:
    done=0
    for i, int1 in enumerate(intervals):
        for j, int2 in enumerate(intervals):
            if i==j:
                pass
            else:
                if int1[0]>=int2[0] and int1[1]<=int2[1]:
                    print(i,j, int1, int2)

                    intervals.remove(int1)
                    
                    done=1
                    break
                if done==1:
                    break
                
                else:
                    if int1[1]>=int2[0] and int1[0]<=int2[0] and int1[1]<=int2[1]:
                        print(i,j, int1, int2)

                        intervals.append([int1[0],int2[1]])
                        intervals.remove(int1)
                        intervals.remove(int2)
                        done=1
                        break
                if done==1:

                    break
        
tot=sum(int1[1]+1-int1[0] for int1 in intervals)
#%%

sort_int=sorted(intervals)

print([sort_int[i][1]<sort_int[i+1][0] for i, inte in enumerate(sort_int[:-1])])
