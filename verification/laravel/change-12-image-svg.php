<?php

// SVG 파일을 image 규칙과 image:allow_svg 규칙으로 각각 검사한다.
use Illuminate\Http\UploadedFile;
use Illuminate\Translation\ArrayLoader;
use Illuminate\Translation\Translator;
use Illuminate\Validation\Factory;

$path = tempnam(sys_get_temp_dir(), 'logo');
file_put_contents($path, '<svg xmlns="http://www.w3.org/2000/svg" width="1" height="1"><rect width="1" height="1"/></svg>');
$logo = new UploadedFile($path, 'logo.svg', null, null, true);
$validation = new Factory(new Translator(new ArrayLoader(), 'en'));

$plain = $validation->make(['logo' => $logo], ['logo' => 'image']);
$allowSvg = $validation->make(['logo' => $logo], ['logo' => 'image:allow_svg']);

echo 'image: ', $plain->passes() ? '통과' : '거부', PHP_EOL;
echo 'image:allow_svg: ', $allowSvg->passes() ? '통과' : '거부', PHP_EOL;
unlink($path);
