<?php

interface ReportSource
{
    public function report(): string;
}

final class Thermometer implements ReportSource
{
    public function report(): string
    {
        return '실내';
    }
}

/**
 * @template T of ReportSource
 * @param T $source
 * @return T
 */
function keepReporting(ReportSource $source): ReportSource
{
    return $source;
}

echo keepReporting(new Thermometer())->report(), PHP_EOL;

keepReporting(new stdClass());
