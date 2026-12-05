<?php

use Illuminate\Translation\ArrayLoader;
use Illuminate\Translation\Translator;
use Illuminate\Validation\Factory;

$validation = new Factory(new Translator(new ArrayLoader(), 'en'));
$input = ['name' => 'Mina', 'email' => 'mina@example.com', 'is_admin' => true];

$validator = $validation->make($input, [
    'name' => ['required', 'string', 'max:50'],
    'email' => ['required', 'email'],
]);

$data = $validator->validated();

echo implode(',', array_keys($data)), PHP_EOL;
