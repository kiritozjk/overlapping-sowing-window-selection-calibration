from itertools import product, permutations
from collections import Counter, deque
from fractions import Fraction
from math import comb
import numpy as np
from scipy.optimize import linprog

W,K=21,7;L=W-K+1
# State: ending dry run length and excluded start-day bit mask.
def feasible(m):
    states={(0,0)}
    for day in range(1,m+W):
        nxt=set()
        for run,mask in states:
            nxt.add((0,mask)); r=min(K,run+1); mm=mask
            if r==K:
                t=day-K+1;a=max(1,t-L+1);b=min(m,t)
                if a<=b:mm|=((1<<(b-a+1))-1)<<(a-1)
            nxt.add((r,mm))
        states=nxt
    return {((1<<m)-1)^mask for _,mask in states}
def check_pattern(mask,m):
    # Interior zero gaps, between successive one runs, must have at least L zeros.
    ones=[i for i in range(m) if mask>>i&1]
    return all(b-a==1 or b-a-1>=L for a,b in zip(ones,ones[1:]))
for m in range(1,23):
    actual=feasible(m)
    # For m<=22 brute force all possible outcome masks is still feasible.
    expected={0}
    # Generate runs separated by >= L zeros, with arbitrary edge gaps.
    def add(start,mask):
        for a in range(start,m):
            for b in range(a,m):
                new=mask|(((1<<(b-a+1))-1)<<a);expected.add(new);add(b+L+1,new)
    add(0,0)
    assert actual==expected,(m,len(actual),len(expected))
    if m in (16,17,22): print('B09 feasible m',m,'count',len(actual))
# Original two types LP, state order 00,01,10,11
Aeq=[[1]*4+[0]*4,[0]*4+[1]*4,[0,0,1,1]*2,[0,1,0,1]+[0]*4,[0]*4+[0,1,0,1]]; b=[.5,.5,.6,.25,.35];c=[0,0,1,1,0,1,0,1]
lo=linprog(c,A_eq=Aeq,b_eq=b,bounds=(0,None),method='highs');hi=linprog(-np.array(c),A_eq=Aeq,b_eq=b,bounds=(0,None),method='highs');assert lo.success and hi.success and abs(lo.fun-.45)<1e-10 and abs(hi.fun+.85)<1e-10
print('B09: LP [.45,.85]; exact DP m=1..22 PASS')
