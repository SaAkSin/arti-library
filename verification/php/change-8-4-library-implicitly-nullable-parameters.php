<?php

function formatCount(int $count = null): int { return $count ?? 0; }
echo formatCount();
