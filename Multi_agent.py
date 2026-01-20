class InventoryAgent:
    def check_inventory(self):
        return 120

class DemandAgent:
    def forecast_demand(self):
        return 150

class ProcurementAgent:
    def order_stock(self, qty):
        print(f"Ordering {qty} units")

inventory_agent = InventoryAgent()
demand_agent = DemandAgent()
procurement_agent = ProcurementAgent()

inventory = inventory_agent.check_inventory()
demand = demand_agent.forecast_demand()

if demand > inventory:
    procurement_agent.order_stock(demand - inventory)
