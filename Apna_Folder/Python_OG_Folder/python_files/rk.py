import os
import shutil

f = open('/Users/AN20379044/Desktop/DB/File_Sample/untitled.csv', 'r')

source = '/Users/AN20379044/Desktop/DB/File_Sample'
destination = '/Users/AN20379044/Desktop/RK'




print(f.read())

#src_path = os.path.join(source, f)
#dst_path = os.path.join(destination, f)
shutil.move(source, destination)





f.close()


#print('Hello')