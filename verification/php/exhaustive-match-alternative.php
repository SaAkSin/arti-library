<?php

enum Light
{
    case Red;
    case Yellow;
    case Green;
}

function nextLight(Light $light): Light
{
    return match ($light) {
        Light::Red => Light::Green,
        Light::Green => Light::Yellow,
        Light::Yellow => Light::Red,
    };
}

foreach (Light::cases() as $light) {
    echo $light->name, ' -> ', nextLight($light)->name, "\n";
}
