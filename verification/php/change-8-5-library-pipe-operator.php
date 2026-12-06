<?php

function addTax(int $amount): int { return $amount + 2; }
function formatTotal(int $amount): string { return $amount . '원'; }
echo 15 |> addTax(...) |> formatTotal(...);
