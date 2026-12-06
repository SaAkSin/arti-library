<?php

class CounterTag
{
    public function label(): string
    {
        return '창구';
    }
}

class NumericTag
{
    public function label(): int
    {
        return 42;
    }
}

function checkedLabel(object $tag): string
{
    if (!is_callable([$tag, 'label'])) {
        throw new TypeError('멤버 없음');
    }

    $label = $tag->label();
    if (!is_string($label)) {
        throw new TypeError('문자열 필요');
    }

    return $label;
}

foreach ([new CounterTag(), new NumericTag(), new stdClass()] as $tag) {
    try {
        echo checkedLabel($tag), ';';
    } catch (TypeError $error) {
        echo $error->getMessage(), ';';
    }
}
