def count_tickets(*groups):
    total = 0
    for count in groups:
        total += count
    return total


print("%d %d %d" % (count_tickets(), count_tickets(3), count_tickets(3, 5)))
