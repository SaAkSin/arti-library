<?php

function describeToken(#[\SensitiveParameter] string $token): string
{
    return is_object(debug_backtrace()[0]['args'][0]) ? '가림' : '노출';
}
echo describeToken('예시용 토큰');
