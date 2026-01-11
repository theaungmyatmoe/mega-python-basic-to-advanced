from pathlib import Path

file = Path("example.txt")
# read
# print(
#     file.read_text()
# )


# overwrite
file.write_text("hello there")
