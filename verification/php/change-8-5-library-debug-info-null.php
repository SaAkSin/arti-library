<?php

class HiddenState
{
    public function __debugInfo() { return null; }
}
ob_start();
var_dump(new HiddenState());
ob_end_clean();
