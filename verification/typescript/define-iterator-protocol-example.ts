class TicketBatch implements IterableIterator<number> {
  private ticket = 2;

  [Symbol.iterator](): IterableIterator<number> {
    return this;
  }

  next(): IteratorResult<number> {
    if (this.ticket > 4) {
      return {value: undefined, done: true};
    }
    return {value: this.ticket++, done: false};
  }
}

const batch = new TicketBatch();
for (const ticket of batch) {
  console.log(ticket);
}
console.log(batch.next().done ? "종료" : "계속");
