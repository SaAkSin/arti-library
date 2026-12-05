<?php

final class Success
{
    public function __construct(public int $data)
    {
    }
}

final class Failure
{
}

foreach ([new Success(42), new Failure()] as $response) {
if ($response instanceof Success) {
    echo "받은 값 {$response->data}\n";
} else {
    echo "실패\n";
}
}
