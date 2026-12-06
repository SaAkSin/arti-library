def scope():
    exec("draft = 5")
    print(locals().get("draft"))

scope()
