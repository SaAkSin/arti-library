def shipping_label(*, code, copies=1, mode="일반"):
    return "{}:{}:{}".format(code, copies, mode)


print(shipping_label(mode="긴급", code="N3"))
