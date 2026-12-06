<?php

#[\Deprecated(message: 'NewFormatter를 사용합니다.')]
trait LegacyFormatter {}
class View { use LegacyFormatter; }
echo '선언됨';
