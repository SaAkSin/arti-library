import queue
import threading


def prepare(region, ready, go, completed):
    ready.put(region)
    go.wait()
    completed.put(region)


ready = queue.Queue()
completed = queue.Queue()
go = threading.Event()
workers = [
    threading.Thread(target=prepare, args=(region, ready, go, completed))
    for region in ("북쪽", "남쪽")
]
for worker in workers:
    worker.start()

print("준비", len({ready.get() for _ in workers}))
go.set()
for worker in workers:
    worker.join()
print("완료", len({completed.get() for _ in workers}))
