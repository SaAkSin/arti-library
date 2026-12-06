<?php

function traceTick(): void
{
    if (($GLOBALS['finishing'] ?? false) === true) {
        echo 'tick';
    }
}
register_tick_function(traceTick(...));
register_shutdown_function(static function (): void {
    $GLOBALS['finishing'] = true;
    declare(ticks=1) { echo '마감,'; }
});
