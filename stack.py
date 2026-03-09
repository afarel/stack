plate_stack = []

plate_stack.append(1)
plate_stack.append(2)
plate_stack.append(3)
last = plate_stack.pop()
print("elemen yang dikeluarkan ", last)

#mengecek stack kosong
if not plate_stack:
    print("stack kosong")


top_element = plate_stack[-1]
print("elemen teratas ", top_element)
print(plate_stack)
