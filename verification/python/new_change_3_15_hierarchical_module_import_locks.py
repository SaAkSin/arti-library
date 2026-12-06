import threading

workers = [threading.Thread(target=lambda: __import__("email.message")) for _ in range(2)]
for worker in workers:
    worker.start()
for worker in workers:
    worker.join()
