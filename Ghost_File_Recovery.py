import os
import time
import shutil

Prod_Folder='c:\prod'
backup_Folder='c:\backup'

files_before=os.listdir(Prod_Folder)

print('Monitoring started..')

while True:
    time.sleep(3)
    files_now=os.listdir(Prod_Folder)

    for file in files_before:
        if file not in files_now:
            print('File deleted:',file)
            backup_file=backup_Folder+file

            if os.path.exists(backup_file):
                shutil.copy(backup_file,Prod_Folder)
                print('File restored:',file)
                f=open('Sample.log.txt','a')
                f.write(file+'restored at'+time.ctime()+"\n")
                f.close()
            else:
                print('Backup was not found')
    files_before=os.listdir(Prod_Folder)
