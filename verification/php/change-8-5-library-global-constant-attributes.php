<?php

#[\Attribute]
class ExampleLabel {}
#[ExampleLabel]
const LABEL = '대기';
echo LABEL;
