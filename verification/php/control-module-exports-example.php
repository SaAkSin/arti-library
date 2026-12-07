<?php

$work = tempnam(sys_get_temp_dir(), "arti-php-module-");
if ($work === false || !unlink($work) || !mkdir($work, 0700)) {
    throw new RuntimeException("임시 모듈 폴더를 만들 수 없음");
}

try {
    file_put_contents($work . "/reader.php", <<<'FILE_0'
<?php
require_once __DIR__ . '/LabelOffice.php';

echo \LabelOffice::title(), "\n";
try {
    \LabelOffice::rawCode();
} catch (\Error $problem) {
    echo "비공개 메서드 접근 거부\n";
}
FILE_0
    );
    file_put_contents($work . "/LabelOffice.php", <<<'FILE_1'
<?php
class LabelOffice
{
    public static function title()
    {
        return '배송표 ' . self::rawCode();
    }

    private static function rawCode()
    {
        return 'A-7';
    }
}
FILE_1
    );
    require $work . "/reader.php";
} finally {
    unlink($work . "/reader.php");
    unlink($work . "/LabelOffice.php");
    rmdir($work);
}
