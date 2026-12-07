import threading


class Inventory:
    def __init__(self):
        self.count = 0
        self.amount = 0
        self.lock = threading.Lock()

    def accept(self, quantity):
        with self.lock:
            self.count += 1
            self.amount += quantity


inventory = Inventory()
start = threading.Barrier(3)


def receive(quantity):
    start.wait()
    for _ in range(20):
        inventory.accept(quantity)


workers = [threading.Thread(target=receive, args=(quantity,)) for quantity in (2, 3)]
for worker in workers:
    worker.start()
start.wait()
for worker in workers:
    worker.join()
print("접수", inventory.count)
print("합계", inventory.amount)
