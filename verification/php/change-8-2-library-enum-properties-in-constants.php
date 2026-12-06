<?php

enum ResultCode: int { case Accepted = 202; }
const CODE = ResultCode::Accepted->value;
echo CODE;
