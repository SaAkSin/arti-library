colors = frozendict(primary="green", secondary="orange")
lookup = {colors: "테마"}
reversed_colors = frozendict(secondary="orange", primary="green")
print(lookup[reversed_colors])
try:
    colors["primary"] = "red"
except TypeError:
    print("수정 금지")
