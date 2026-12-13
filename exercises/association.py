"""Apriori aday birleştirme/budama ve birliktelik kuralları."""
from itertools import combinations


def book_baskets():
    """Basılı s.304 Tablo12-1: beş alışveriş, ürünler İngilizce etiketli."""
    return [frozenset(x) for x in [
        ['bread','milk'],['bread','tea','coffee','egg'],
        ['milk','tea','coffee','cola'],['bread','milk','tea','coffee'],
        ['bread','milk','tea','cola']]]


def support(transactions, items):
    transactions = [frozenset(t) for t in transactions]
    if not transactions:
        raise ValueError('En az bir alışveriş gerekir')
    items = frozenset(items)
    return sum(items <= t for t in transactions)/len(transactions)


def apriori(transactions, min_support=.6):
    """Frekanslı k-kümeleri birleştir; eksik alt kümesi olan adayları buda."""
    if not 0 < min_support <= 1:
        raise ValueError('min_support (0,1] aralığında olmalı')
    transactions = [frozenset(t) for t in transactions]
    if not transactions:
        raise ValueError('En az bir alışveriş gerekir')
    candidates = {frozenset([item]) for t in transactions for item in t}
    frequent = {}
    size = 1
    while candidates:
        level = {}
        for candidate in sorted(candidates,key=lambda x: tuple(sorted(x))):
            value = support(transactions,candidate)
            if value >= min_support:
                level[candidate] = value
        frequent.update(level)
        previous = set(level)
        size += 1
        candidates = {left | right for left in previous for right in previous
                      if len(left | right) == size}
        candidates = {c for c in candidates
                      if all(frozenset(s) in previous for s in combinations(sorted(c),size-1))}
    return frequent


def association_rules(frequent, min_confidence=.6):
    """Tüm boş olmayan ayrık öncül/sonuç bölmelerini değerlendir."""
    if not 0 <= min_confidence <= 1:
        raise ValueError('min_confidence [0,1] aralığında olmalı')
    rules = []
    for itemset, joint in sorted(frequent.items(),key=lambda pair: (len(pair[0]),tuple(sorted(pair[0])))):
        for length in range(1,len(itemset)):
            for part in combinations(sorted(itemset),length):
                antecedent = frozenset(part)
                consequent = itemset-antecedent
                confidence = joint/frequent[antecedent]
                if confidence >= min_confidence:
                    rules.append(dict(antecedent=antecedent,consequent=consequent,
                                      support=joint,confidence=confidence,
                                      lift=confidence/frequent[consequent]))
    return rules
