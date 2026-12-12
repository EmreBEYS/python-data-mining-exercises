"""Basılı s. 31-43: test edilebilir fonksiyon uyarlamaları."""
import math

def age_from_year(birth_year, reference_year=2019):
    """Yıl farkını verir; doğum günü bilinmediği için tamamlanmış yaş değildir."""
    birth_year = int(birth_year)
    if birth_year > reference_year:
        raise ValueError('Doğum yılı gelecek olamaz')
    return reference_year - birth_year

def circle_metrics(radius):
    """Negatif olmayan yarıçap için (çevre, alan) döndürür."""
    radius = float(radius)
    if not math.isfinite(radius) or radius < 0:
        raise ValueError('Yarıçap sonlu ve negatif olmayan bir sayı olmalı')
    return 2 * math.pi * radius, math.pi * radius**2

def linear_transform(value):
    return 3 * value + 5

def fruit_transform(value):
    return value + 3

class Fruit:
    def __init__(self, name, color):
        self.name = name
        self.color = color
