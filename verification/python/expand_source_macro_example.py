import ast


def build_prints(values):
    body = []
    for value in values:
        call = ast.Call(
            func=ast.Name(id="print", ctx=ast.Load()),
            args=[ast.Constant(value=value)],
            keywords=[],
        )
        body.append(ast.Expr(value=call))
    return ast.fix_missing_locations(ast.Module(body=body, type_ignores=[]))


program = compile(build_prints([21, 23]), "<generated-readings>", "exec")
print("변환 완료")
exec(program, {"__builtins__": {"print": print}})
