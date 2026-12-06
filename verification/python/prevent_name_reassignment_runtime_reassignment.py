from typing import Final

def read_labels() -> list[str]:
    return ["box"]

labels: Final[list[str]] = read_labels()
labels.append("tray")
print(labels)
labels = ["shelf"]
print(labels)
