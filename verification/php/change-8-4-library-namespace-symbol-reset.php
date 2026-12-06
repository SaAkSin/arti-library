<?php

namespace Service {
    function display() { return '안내'; }
}
namespace Tools {
    function announce() { return '공지'; }
}
namespace Service {
    use function Tools\announce as display;
    echo display();
}
