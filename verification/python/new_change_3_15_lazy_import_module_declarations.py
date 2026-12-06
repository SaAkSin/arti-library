import sys

__lazy_modules__ = ["fractions"]
import fractions
print("fractions" in sys.modules)
print(fractions.Fraction(2, 3))
