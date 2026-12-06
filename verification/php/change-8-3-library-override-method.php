<?php

class BaseRenderer {}
class ChildRenderer extends BaseRenderer
{
    #[\Override]
    public function render(): void {}
}
echo '선언됨';
