<?php

final class Parcel
{
    public function __construct(public string $label)
    {
    }
}

function take(?Parcel &$slot): Parcel
{
    if ($slot === null) {
        throw new LogicException('비어 있는 자리');
    }
    $parcel = $slot;
    $slot = null;
    return $parcel;
}

$source = new Parcel('북쪽');
$alias = $source;
$destination = take($source);
echo '대상: ', $destination->label, PHP_EOL;
echo $source === null ? '원래 자리 비움' : '원본 남음', PHP_EOL;
echo $alias === $destination ? '별칭으로 접근 가능' : '대상 다름', PHP_EOL;
