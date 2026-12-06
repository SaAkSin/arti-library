import __future__

code = compile("from .__future__ import annotations", "<fixture>", "exec")
print(bool(code.co_flags & __future__.annotations.compiler_flag))
