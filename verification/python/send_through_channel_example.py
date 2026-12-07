import queue
import threading


def send(outbox, producer, count):
    outbox.put((producer, count))


outbox = queue.Queue()
workers = [
    threading.Thread(target=send, args=(outbox, producer, count))
    for producer, count in (("북쪽", 2), ("남쪽", 3))
]
for worker in workers:
    worker.start()

messages = [outbox.get() for _ in workers]
for worker in workers:
    worker.join()
print("접수", len({producer for producer, _ in messages}))
print("합계", sum(count for _, count in messages))
