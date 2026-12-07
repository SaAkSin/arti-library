import multiprocessing


def add_batch(total, ready, go):
    ready.put("준비")
    go.wait()
    for _ in range(20):
        with total.get_lock():
            total.value += 1


if __name__ == "__main__":
    context = multiprocessing.get_context("spawn")
    total = context.Value("i", 0)
    ready = context.Queue()
    go = context.Event()
    workers = [context.Process(target=add_batch, args=(total, ready, go)) for _ in range(2)]
    for worker in workers:
        worker.start()
    for _ in workers:
        ready.get()
    go.set()
    for worker in workers:
        worker.join()
        if worker.exitcode != 0:
            raise RuntimeError("자식 프로세스 실패")
    ready.close()
    print("접수", len(workers) * 20)
    print("최종 값", total.value)
