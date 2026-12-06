<?php

foreach (array(null, '', 0, false) as $value) {
    echo $value === null ? "missing\n" : "present\n";
}
