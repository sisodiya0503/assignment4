try:
  file1 = open("sample.txt", "r")
  print(file1.read())
  file1.close()
except FileNotFoundError:
      print("File not found")
