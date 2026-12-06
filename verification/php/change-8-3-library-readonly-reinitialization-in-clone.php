<?php

final class Token
{
    public function __construct(public readonly stdClass $details) {}
    public function __clone() { $this->details = clone $this->details; }
}
$token = new Token(new stdClass());
$cloned = clone $token;
echo $token->details !== $cloned->details ? '서로 다름' : '같음';
