<?php

use Composer\InstalledVersions;
use Illuminate\Foundation\Application;

// 검증 설치에서 Composer가 고른 패키지와 실제 로드된 프레임워크를 비교합니다.
$constraint = json_decode(
    file_get_contents(InstalledVersions::getRootPackage()['install_path'].'/composer.json'),
    true,
    flags: JSON_THROW_ON_ERROR
)['require']['laravel/framework'];
$major = (int) explode('.', Application::VERSION)[0];

if ($constraint !== '^'.$major.'.0') {
    throw new LogicException('요청한 제약과 설치된 주 버전이 다릅니다.');
}
echo $major >= 13 ? '새 프레임워크 제약' : '이전 프레임워크 제약';
