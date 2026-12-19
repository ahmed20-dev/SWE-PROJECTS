import json
from manager import PriceTracker
class Storage:
    JSON_FILE = "items.json"

    def save_item(self, items):
        data = []
        for item in items:
            data.append({
                "item" : self.item,
                "price": self.price
            })

            

