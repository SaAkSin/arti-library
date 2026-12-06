def marker():
    """
        첫 줄
          둘째 줄
    """

print([len(line)-len(line.lstrip()) for line in marker.__doc__.splitlines() if line.strip()])
