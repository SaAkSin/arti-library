<?php

use Illuminate\Validation\Rule;

use Illuminate\Translation\ArrayLoader;
use Illuminate\Translation\Translator;
use Illuminate\Validation\Factory;

$validation = new Factory(new Translator(new ArrayLoader(), 'en'));

$rules = ['state' => ['required', Rule::in(['draft', 'published'])]];

echo $validation->make(['state' => 'draft'], $rules)->passes() ? '초안 통과' : '초안 거부';
echo ' / ', $validation->make(['state' => 'unknown'], $rules)->passes() ? '미정 통과' : '미정 거부';
