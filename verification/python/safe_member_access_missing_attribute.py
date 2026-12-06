class Depot:
    def __init__(self, code):
        self.code = code


class Delivery:
    def __init__(self, depot):
        self.depot = depot


def depot_code(delivery):
    depot = delivery.depot if delivery is not None else None
    return depot.code if depot is not None else None


print(depot_code(None), depot_code(Delivery(None)), depot_code(Delivery(Depot("N3"))))
depot_code(Delivery(object()))
