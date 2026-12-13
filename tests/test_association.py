from itertools import combinations
import pytest
from exercises.association import support,apriori,association_rules,book_baskets


def test_book_rule_manual_support_confidence_lift():
    baskets=book_baskets()
    rules=association_rules(apriori(baskets,.4))
    rule=next(r for r in rules if r['antecedent']=={'milk','tea'} and r['consequent']=={'coffee'})
    assert rule['support'] == pytest.approx(2/5)
    assert rule['confidence'] == pytest.approx(2/3)
    assert rule['lift'] == pytest.approx(10/9)


def test_apriori_matches_independent_exhaustive_oracle():
    baskets=book_baskets(); products=sorted(set().union(*baskets))
    expected={}
    for length in range(1,len(products)+1):
        for subset in combinations(products,length):
            value=sum(all(item in t for item in subset) for t in baskets)/len(baskets)
            if value >= .4: expected[frozenset(subset)]=value
    assert apriori(baskets,.4) == expected


def test_threshold_prunes_triples_and_duplicates_count_once():
    frequent=apriori(book_baskets(),.6)
    assert frequent[frozenset(['milk','tea'])] == .6
    assert all(len(items)<=2 for items in frequent)
    assert support([['a','a'],['b']],['a']) == .5
    for rule in association_rules(frequent):
        assert not rule['antecedent'] & rule['consequent']
        assert rule['confidence'] <= 1


def test_empty_basket_counts_in_denominator_and_no_transactions_rejected():
    assert apriori([['a'],[]],.5) == {frozenset(['a']):.5}
    assert apriori([[],[]]) == {}
    with pytest.raises(ValueError): apriori([])
    with pytest.raises(ValueError): support([],['a'])


@pytest.mark.parametrize('threshold',[0,1.1])
def test_invalid_support_threshold(threshold):
    with pytest.raises(ValueError): apriori(book_baskets(),threshold)
