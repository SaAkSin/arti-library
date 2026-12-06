from enum import Enum


class Phase(Enum):
    QUEUED = "queued"
    STORED = "stored"


print(" ".join(phase.name for phase in Phase))
print(isinstance(Phase.QUEUED, Phase), isinstance("queued", Phase))
