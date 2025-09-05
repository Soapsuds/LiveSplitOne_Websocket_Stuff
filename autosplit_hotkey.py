# follow.py
#
# Follow a file like tail -f.
import subprocess
import time

def follow(thefile):
    thefile.seek(0,2)
    while True:
        line = thefile.readline()
        if not line:
            time.sleep(0.1)
            continue
        yield line

if __name__ == '__main__':
    logfile = open("log.txt","r")
    loglines = follow(logfile)
    for line in loglines:
        if "split" in line or "start" in line:
            subprocess.run(["ydotool", "key", "79:1", "79:0"])
