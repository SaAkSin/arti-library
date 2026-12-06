<?php

set_exception_handler(static function (Throwable $error): void { echo $error->getMessage(); });
register_shutdown_function(static function (): void { throw new RuntimeException('마감'); });
