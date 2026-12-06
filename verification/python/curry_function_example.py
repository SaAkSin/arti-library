def total_cost(price, quantity, delivery):
    return price * quantity + delivery


def curried_cost(price):
    def with_quantity(quantity):
        def with_delivery(delivery):
            return total_cost(price, quantity, delivery)
        return with_delivery
    return with_quantity


quantity_for_five = curried_cost(5)
print(quantity_for_five(3)(2), quantity_for_five(4)(2))
