<?php

trait Tally { public static int $total = 0; }
class Ledger { use Tally; }
class ExtraLedger extends Ledger { use Tally; }
ExtraLedger::$total = 4;
echo Ledger::$total, ',', ExtraLedger::$total;
