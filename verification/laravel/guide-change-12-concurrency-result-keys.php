<?php

use Illuminate\Concurrency\ProcessDriver;
use Illuminate\Foundation\Application;
use Illuminate\Process\Factory;

// 기본 프로세스 드라이버가 실행할 격리된 Artisan 명령을 준비합니다.
// 검증기의 -n 정책을 Artisan 자식 프로세스에도 적용합니다.
foreach (['PHPRC' => '/dev/null', 'PHP_INI_SCAN_DIR' => ''] as $setting => $value) {
    putenv($setting.'='.$value);
    $_SERVER[$setting] = $_ENV[$setting] = $value;
}

$worker = tempnam(sys_get_temp_dir(), 'library-concurrency-');
if ($worker === false) {
    throw new RuntimeException('작업 명령 임시 파일을 만들 수 없습니다.');
}

$bootstrap = <<<'PHP'
<?php
ini_set('memory_limit', '512M');
ini_set('display_errors', 'stderr');
error_reporting(-1);
require LIBRARY_CASE_AUTOLOAD;

$command = new Illuminate\Concurrency\Console\InvokeSerializedClosureCommand();
$command->setLaravel(new Illuminate\Foundation\Application(__DIR__));
exit($command->run(
    new Symfony\Component\Console\Input\ArrayInput([]),
    new Symfony\Component\Console\Output\ConsoleOutput()
));
PHP;

try {
    $autoload = var_export(ini_get('auto_prepend_file'), true);
    file_put_contents($worker, str_replace('LIBRARY_CASE_AUTOLOAD', $autoload, $bootstrap));
    define('ARTISAN_BINARY', $worker);
    new Application(__DIR__);

    $result = (new ProcessDriver(new Factory()))->run([
        'pages' => static fn () => 12,
        'drafts' => static fn () => 3,
    ]);
    echo implode(',', array_keys($result)), ':', implode(',', $result);
} finally {
    unlink($worker);
}
