<?php

function readonly(): bool { return true; }
echo readonly() ? "읽기" : "쓰기";
