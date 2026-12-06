<?php

use Illuminate\Container\Container;
use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Translation\ArrayLoader;
use Illuminate\Translation\Translator;
use Illuminate\Validation\Factory;
use Illuminate\Contracts\Validation\Factory as FactoryContract;

final class StoreLabelRequest extends FormRequest
{
    public function authorize(): bool
    {
        return true;
    }

    public function rules(): array
    {
        return ['label' => ['required', 'string', 'max:40']];
    }
}

$app = new Container();
$app->instance(FactoryContract::class, new Factory(new Translator(new ArrayLoader(), 'en')));
$request = StoreLabelRequest::create('/labels', 'POST', ['label' => '대기', 'team_id' => 7]);
$request->setContainer($app);
$request->validateResolved();
echo json_encode($request->validated(), JSON_UNESCAPED_UNICODE);
