<?php

interface Catalog { public const int LIMIT = 12; }
class SmallCatalog implements Catalog {}
echo SmallCatalog::LIMIT;
