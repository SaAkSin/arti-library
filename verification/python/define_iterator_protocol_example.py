class TicketBatch:
    def __init__(self):
        self.ticket = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.ticket > 4:
            raise StopIteration
        ticket = self.ticket
        self.ticket += 1
        return ticket


batch = TicketBatch()
for ticket in batch:
    print(ticket)
print(next(batch, "종료"))
