class QueueItem[Entry = str]:
    pass

print(QueueItem.__type_params__[0].__default__.__name__)
