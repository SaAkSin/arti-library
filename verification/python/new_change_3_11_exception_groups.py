try:
    raise ExceptionGroup("수집", [ValueError("범위"), LookupError("항목")])
except* ValueError as group:
    print(group.exceptions[0])
except* LookupError as group:
    print(group.exceptions[0])
