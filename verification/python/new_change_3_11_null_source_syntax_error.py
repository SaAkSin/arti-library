source = "reading = 4" + chr(0)
try:
    compile(source, "<계측식>", "exec")
except (ValueError, SyntaxError) as error:
    print(type(error).__name__)
