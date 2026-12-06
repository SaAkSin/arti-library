import sys

def run():
    cost = 12
    fields = sys._getframe().f_locals
    fields["cost"] = 18
    print(cost)

run()
