# -*- coding: utf-8 -*-
from __future__ import with_statement
from tempfile import TemporaryFile


def inspect_file(fail):
    handle = TemporaryFile(mode="w+")
    try:
        with handle:
            handle.write("측정")
            if fail:
                raise ValueError("작업 실패")
            print("작업 완료")
    except ValueError:
        print("작업 실패")
    print("반납: %s" % handle.closed)


inspect_file(False)
inspect_file(True)
