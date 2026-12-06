import multiprocessing
import random
import time
from datetime import datetime

def show_time():
    time.sleep(random.uniform(0, 1))

    print(f"Process {multiprocessing.current_process().name}: "
          f"{datetime.now().strftime('%H:%M:%S.%f')}")

if __name__ == "__main__":
    processes = []
    for i in range(3):
        p = multiprocessing.Process(target=show_time)
        processes.append(p)
        p.start()  
      
    for p in processes:
        p.join()

    print("All processes completed.")
