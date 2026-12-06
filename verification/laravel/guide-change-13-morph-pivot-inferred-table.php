<?php

use Illuminate\Database\Eloquent\Relations\MorphPivot;

class TagBinding extends MorphPivot {}
echo (new TagBinding())->getTable();
