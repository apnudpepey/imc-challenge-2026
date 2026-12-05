from datamodel import TradingState, Order
from typing import Dict, List

class Trader:
    def run(self, state: TradingState):
        result: Dict[str, List[Order]] = {}

        for product in state.order_depths:
            orders: List[Order] = []
            # strategy goes here later
            result[product] = orders

        conversions = 0
        trader_data = ""
        return result, conversions, trader_data