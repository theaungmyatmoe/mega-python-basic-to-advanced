from pathlib import Path

p = Path("example.txt") # name
print(p.suffix)
print(p.name)
print(p.is_absolute())
print(p.is_file())