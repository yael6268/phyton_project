import csv

def count_word(path):
    with open (path,'r') as file:
      contain= file.read()
    return len(contain.split())


print(count_word('lesson_3.py'))


def write():
  with open ('data.csv','w')as csv_file:
     writer=csv.writer(csv_file)
     writer.writerow(["dan","lev",18,"bb"])
     writer.writerow(["ben", "choen", 25, "jm"])
  return csv_file

write()
with open('data.csv', 'r') as file:
    contain = file.read()
print(contain)