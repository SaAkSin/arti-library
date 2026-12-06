<?php

foreach (array(7, '7', 7.0, false, null) as $value) {
    echo is_int($value) ? "integer\n" : "other\n";
}
