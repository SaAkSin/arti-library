def response():
    return "상태"

try:
    response.__code__.co_lnotab
except AttributeError:
    print("제거")
else:
    print("있음")
