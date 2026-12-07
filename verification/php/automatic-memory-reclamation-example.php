<?php

$value = (object) ['label' => '측정 자료'];
$alias = $value;
$observer = WeakReference::create($value);

unset($value);
echo '남은 이름: ', $alias->label, PHP_EOL;
echo $observer->get() !== null ? '관찰 가능' : '대상 없음', PHP_EOL;
unset($alias);
echo $observer->get() === null ? '대상 없음' : '대상 남음', PHP_EOL;
