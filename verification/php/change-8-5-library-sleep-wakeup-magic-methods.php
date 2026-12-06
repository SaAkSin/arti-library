<?php

final class Preference
{
    public string $theme = 'light';

    public function __sleep(): array
    {
        return ['theme'];
    }

    public function __wakeup(): void
    {
        $this->theme = strtoupper($this->theme);
    }
}
echo unserialize(serialize(new Preference()))->theme;
