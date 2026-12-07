<?php

declare(strict_types=1);

interface Labelled
{
    public function label(): string;
}

interface Priced
{
    public function cents(): int;
}

final class Coffee implements Labelled, Priced
{
    public function label(): string
    {
        return '원두';
    }

    public function cents(): int
    {
        return 500;
    }
}

function describeLabel(string|int $label): string
{
    return (string) $label;
}

function packItem(Labelled&Priced $item): string
{
    return $item->label() . ' ' . $item->cents();
}

echo describeLabel(500), PHP_EOL;
echo packItem(new Coffee()), PHP_EOL;

final class NameOnly implements Labelled
{
    public function label(): string
    {
        return '차';
    }
}

packItem(new NameOnly());
