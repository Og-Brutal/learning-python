import time
atttempt=0
max_retries=5
wait_time=1

while atttempt<max_retries:
    print("attempt",atttempt+1,"wait-time",wait_time)
    time.sleep(wait_time)
    atttempt+=1
    wait_time*=2


