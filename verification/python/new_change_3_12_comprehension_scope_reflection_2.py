def summarize():
    return [8 // value for value in (0,)]

try:
    summarize()
except ZeroDivisionError as exc:
    frame = exc.__traceback__
    while frame.tb_next:
        frame = frame.tb_next
    print(frame.tb_frame.f_code.co_name)
