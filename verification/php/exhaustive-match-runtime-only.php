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
    };
}

echo "갈래가 빠져도 실행은 시작됨\n";
echo nextLight(Light::Red)->name, "\n";
echo nextLight(Light::Yellow)->name, "\n";
