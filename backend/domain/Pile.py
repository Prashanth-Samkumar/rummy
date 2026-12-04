from enum import Enum
from dataclasses import dataclass
from card import Card

class pileType(Enum):
    Stock = "stock"
    Discard = "discard"

class pile:
    _pile_type : pileType
    cards : list[card] 

    def cardsCount(self):
        return len(self.cards)
    
    def showPile(self):
        if _pile_type is pileType.Discard:
            return 
        return cards