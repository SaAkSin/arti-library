<?php

use Illuminate\Translation\ArrayLoader;
use Illuminate\Translation\Translator;
use Illuminate\Validation\Factory;

$validation = new Factory(new Translator(new ArrayLoader(), 'en'));

$validator = $validation->make(['title' => '도서', 'summary' => '신간'], [
    'title' => 'required|string',
    'summary' => 'required|string',
]);

$fields = $validator->safe()->only(['title']);

echo implode(',', array_keys($fields));
