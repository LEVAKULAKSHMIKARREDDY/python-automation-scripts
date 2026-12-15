from threading import Thread,Lock,RLock
from time import sleep
def Task_1(name):
    print(f"Task is started.....\nstrated  {name}")
    sleep(2)
    print(f"Task ended .....\nCompleted {name}")
def Task_2(name):
    print(f"Task is started.....\nstrated  {name}")
    sleep(2)
    print(f"Task ended .....\nCompleted {name}") 
T1=Thread(target=Task_1,args=("Learning",))
T2=Thread(target=Task_2,args=("Shifiting",))
T1.start()
T2.start()
T1.join()
T2.join()