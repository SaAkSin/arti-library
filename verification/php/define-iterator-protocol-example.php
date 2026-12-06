<?php

final class TicketBatch implements Iterator
{
    private int $ticket = 0;

    public function rewind(): void
    {
        $this->ticket = 2;
    }

    public function current(): int
    {
        return $this->ticket;
    }

    public function key(): int
    {
        return $this->ticket - 2;
    }

    public function next(): void
    {
        $this->ticket++;
    }

    public function valid(): bool
    {
        return $this->ticket >= 2 && $this->ticket <= 4;
    }
}

$batch = new TicketBatch();
foreach ($batch as $ticket) {
    echo $ticket, PHP_EOL;
}
echo $batch->valid() ? '계속' : '종료';
