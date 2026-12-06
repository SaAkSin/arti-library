for error_type in (ImportError, ModuleNotFoundError):
    answer = repr(error_type("미발견", name="schedule", path="config.py"))
    print("schedule" in answer, "config.py" in answer)
