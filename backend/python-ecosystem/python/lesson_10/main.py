file = open('data_read.txt', 'r', encoding="utf-8")
content = file.read()
file.close()
print(content)


f = open('data_write.txt', 'w')
f.write("Приветик")
f.write("You")
f.close()

f = open('data_write.txt', 'w')
f.write("AAAAAAAAAAAAAAAAA")
f.write("DDDDDDDDDD")
f.close()