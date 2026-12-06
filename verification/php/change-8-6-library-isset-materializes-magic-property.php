<?php

class LazyLabel
{
    public function __isset(string $name): bool
    {
        $this->{$name} = '생성';
        return true;
    }

    public function __get(string $name): mixed
    {
        echo '재호출,';
        return '조회';
    }

    public function __set(string $name, mixed $value): void
    {
        $this->{$name} = $value;
    }
}

#[\AllowDynamicProperties]
class MaterializedLabel extends LazyLabel {}
$label = new MaterializedLabel();
echo $label->display ?? '기본';
