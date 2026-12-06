def labels_for(boxes):
    return boxes * 2


print("%d %d" % (labels_for(3), labels_for(5)))
