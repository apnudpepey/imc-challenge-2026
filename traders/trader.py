from datamodel import TradingState, Order
from typing import Dict, List

PEPPER = "INTARIAN_PEPPER_ROOT"
LIMIT = 80


class Trader:
    def run(self, state: TradingState):
        result: Dict[str, List[Order]] = {}

        for product in state.order_depths:
            orders: List[Order] = []
            order_depth = state.order_depths[product]
            position = state.position.get(product, 0)

            if product == PEPPER:
                room = LIMIT - position                    
                for ask_price in sorted(order_depth.sell_orders):
                    ask_volume = abs(order_depth.sell_orders[ask_price])                   
                    qty = min(room, ask_volume)
                    if qty > 0:
                        orders.append(Order(product, ask_price, qty))  
                        room -= qty

            result[product] = orders

        return result, 0, ""