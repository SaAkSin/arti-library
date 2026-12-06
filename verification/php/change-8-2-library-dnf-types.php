<?php

interface Printable {}
interface Pageable {}
final class Report implements Printable, Pageable {}
function pageCount((Printable&Pageable)|int $input): int
{
    return is_int($input) ? $input : 1;
}
echo pageCount(new Report()), ',', pageCount(4);
