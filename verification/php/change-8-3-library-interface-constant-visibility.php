<?php

interface Theme { public const COLOR = 'blue'; }
class DefaultTheme implements Theme { protected const COLOR = 'gray'; }
echo '선언됨';
