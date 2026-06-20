import os

print("a2.txt")
with open("a2.txt","r") as f:
    for line in f:
        print(line.strip())
print()

print("a2.txt")
with open("a2.txt","r") as f:
    for line in f:
        words = line.split()
        print(len(words), "words ->", line.strip())
print()

print("=== Merging Notes ===")
if os.path.exists("a3.txt"):
    print("a3.txt aldready exists - overwriting")
else:
    print("a3.txt not found - creating now")

content = ''
with open('a2.txt','r')as f:
    content += '---a2.txt---\n'
    content += f.read() + '\n'

with open('a3.txt','r')as f:
    content += '---a3.txt---\n'
    content += f.read() + '\n'

print(content)

with open('a3.txt','w')as out:
 out.write(content)
print('saved to a3.txt')

with open('a3.txt','r')as f:
  print(f.read())
  print()


if os.path.exists("a2.txt"):
    os.remove("a2.txt")
    print("a2.txt deleted")

else:
    print("a2.txt does not exist")