<?php

#[Attribute(Attribute::TARGET_FUNCTION)]
final class Route
{
    public function __construct(public string $path)
    {
        echo '속성 인스턴스 생성', PHP_EOL;
    }
}

#[Route('/readings')]
function readings(): int
{
    return 21;
}

$declaration = new ReflectionFunction('readings');
$route = $declaration->getAttributes(Route::class)[0];
echo '메타데이터: ', $route->getArguments()[0], PHP_EOL;
echo '함수 값: ', readings(), PHP_EOL;
$route->newInstance();
