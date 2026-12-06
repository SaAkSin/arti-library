<?php

#[\DelayedTargetValidation]
#[\Override]
function guarded(): void {}
$attribute = (new ReflectionFunction('guarded'))->getAttributes(Override::class)[0];
try {
    $attribute->newInstance();
} catch (Error $error) {
    echo str_contains($error->getMessage(), 'target') ? '대상 오류' : '다른 오류';
}
