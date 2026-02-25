import os
import sys
if len(sys.argv) > 1:
    inpath = sys.argv[1]
else:
    inpath = input("运行文件地址:")    
    with open(inpath,'r',encoding="utf-8") as file:
        lines=file.readlines()
        is_start=False
        for line in lines:
           if not "start" in line and not is_start:
               continue
           if "start" in line:
               is_start=True
               continue
           if "end" in line:
               break
           if "out" in line:
                os.system(f"echo {line[4:]}")

