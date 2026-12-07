class MissingShippingLabel(Exception):
    def __init__(self, shipment):
        super().__init__("배송표 없음")
        self.shipment = shipment

try:
    raise MissingShippingLabel("S-42")
except MissingShippingLabel as problem:
    print(problem, problem.shipment)
