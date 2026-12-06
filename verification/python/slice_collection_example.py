queue = [{"count": 3}, {"count": 4}, {"count": 5}]
window = queue[1:2]
window[0]["count"] = 6
window.append({"count": 7})
print(queue[1]["count"], len(queue), len(window))
print(queue[20:21])
