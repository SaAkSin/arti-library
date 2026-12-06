type Receipt[Item: Ledger] = tuple[Item, Ledger]
class Ledger:
    pass

alias_bound = Receipt.__type_params__[0].__bound__
print(Receipt.__name__, alias_bound.__name__, Receipt.__value__.__args__[1].__name__)
