source = 'assert False, "진단 포함"\nprint("실행")\n'

for level in (0, 1):
    program = compile(source, "<build-profile>", "exec", optimize=level)
    print("최적화:", level)
    try:
        exec(program)
    except AssertionError as error:
        print(error)
