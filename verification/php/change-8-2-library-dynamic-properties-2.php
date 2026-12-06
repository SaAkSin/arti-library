<?php

#[\AllowDynamicProperties]
class Preferences {}
final class DisplayPreferences extends Preferences {}
$settings = new DisplayPreferences();
$settings->columns = 3;
echo $settings->columns;
