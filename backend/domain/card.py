from enum import Enum
from dataclasses import dataclass

class Suit(Enum):
    HEARTS = "H"
    SPADES = "S"
    CLUBS = "C"
    DIAMONDS = "D"

class Rank(Enum):
    JOKER = 0
    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13 

@dataclass(frozen=True)
class Card:
    rank : Rank
    suit : Suit | None # suit is None for printed joker
    copy_no : int

    
    