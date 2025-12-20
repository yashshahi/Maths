import itertools
import math

Values='23456789TJQKA'
SUITS='CDHS'

def main():
    cards = []
    for value in Values:
        for suit in SUITS:
            cards.append(value + suit)
    
    subsets = list(itertools.combinations(cards,5))
    print(len(subsets))

    # print(math.comb(52,5))

import itertools
import math

Values='23456789TJQKA'
SUITS='CDHS'

def main():
    cards = []
    for value in Values:
        for suit in SUITS:
            cards.append(value + suit)
    
    subsets = list(itertools.combinations(cards,5))
    print(len(subsets))

    print(math.comb(52,5))

if __name__=='__main__':
    main()
