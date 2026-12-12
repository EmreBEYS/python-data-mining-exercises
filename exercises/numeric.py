"""Kütüphane kullanmadan temel sayısal işlemler."""
import math

def mean(values):
    values=list(values)
    if not values: raise ValueError('Boş veri')
    return sum(values)/len(values)

def variance(values,ddof=0):
    values=list(values)
    if ddof not in (0,1) or len(values)<=ddof: raise ValueError('Yetersiz veri veya ddof')
    center=mean(values)
    return sum((value-center)**2 for value in values)/(len(values)-ddof)

def minkowski(left,right,p=2):
    left,right=list(left),list(right)
    if not left or len(left)!=len(right): raise ValueError('Eşit ve pozitif boyut gerekli')
    if p<1: raise ValueError('Metrik için p>=1 olmalı')
    if math.isinf(p): return max(abs(a-b) for a,b in zip(left,right))
    return sum(abs(a-b)**p for a,b in zip(left,right))**(1/p)

def cosine(left,right):
    if len(left)!=len(right) or not left: raise ValueError('Boyut hatası')
    denom=math.sqrt(sum(a*a for a in left)*sum(b*b for b in right))
    if denom==0: raise ValueError('Sıfır vektörün kosinüsü tanımsız')
    return sum(a*b for a,b in zip(left,right))/denom

def minmax(values):
    values=list(values)
    if not values: raise ValueError('Boş veri')
    low,high=min(values),max(values)
    return [(v-low)/(high-low) if high!=low else 0.0 for v in values]

def zscore(values,ddof=0):
    values=list(values)
    center=mean(values)
    scale=math.sqrt(variance(values,ddof))
    return [(v-center)/scale if scale else 0.0 for v in values]
