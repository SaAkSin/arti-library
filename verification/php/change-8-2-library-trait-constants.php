<?php

trait RetryLimit { public const TRIES = 3; }
final class Worker { use RetryLimit; }
echo Worker::TRIES;
