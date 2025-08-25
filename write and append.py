file1=open("output.txt","w")
writing=file1.write("Hello,python!")
file1.close()
#print(writing)
file1.close()


file1=open("output.txt","a")
(file1.write("\nlearning file handling in python"))
file1.close()
file1=open("output.txt","r")
print(file1.read())
file1.close()