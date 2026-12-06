<?php

namespace PHPUnit\Framework {
    // 프레임워크의 종료 처리에 넘길 PHPUnit 호출자 타입만 제공합니다.
    if (!class_exists(TestCase::class)) {
        abstract class TestCase {}
    }
}

namespace {
    use Illuminate\Foundation\Testing\Concerns\InteractsWithTestCaseLifecycle;
    use Illuminate\Support\Str;
    use PHPUnit\Framework\TestCase;

    class ReportTestLifecycle extends TestCase
    {
        use InteractsWithTestCaseLifecycle;

        protected $app = null;

        public function endExample(): void
        {
            $this->tearDownTheTestEnvironment();
        }
    }

    Str::createRandomStringsUsing(fn () => 'fixed');
    (new ReportTestLifecycle())->endExample();
    echo Str::random(8) === 'fixed' ? '팩터리 유지' : '팩터리 초기화';
}
