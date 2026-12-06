<?php

$broken = "\xED";
var_dump(strlen($broken), preg_match_all('/./us', $broken));
