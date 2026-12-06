import copy
import pickle

class Prefix:
    role = "기반"

class Report(Prefix):
    pass

lookup = super(Report, Report())
for rebuild in (copy.copy, lambda obj: pickle.loads(pickle.dumps(obj))):
    try:
        replica = rebuild(lookup)
    except (TypeError, pickle.PicklingError):
        print("지원 안 함")
    else:
        print(replica.role if isinstance(replica, super) else "super 아님")
