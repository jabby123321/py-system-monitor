import cpu
import ram
import disk
import network

import time
import sys

def main():
    cpu.initialise_history()
    ns = network.NetworkStats()

    try:
        while True: 
            print("CPU Usage")       
            cpu.get_usage()
            print(cpu.get_history(length = 5, per_core=False))

            print(" ")
            print("RAM Usage")
            print("Total:" + str(ram.get_total(format="gb")) + " GB")
            ram.get_percentage()
            print(ram.get_history(length = 5))

            print("Disk Usage")
            print(str(disk.get_percentage()) + "%")

            print("Network Throughput:")
            ns.poll()
            print(str(ns))

            print("--------------------------------------------------")
            time.sleep(1)
    except KeyboardInterrupt:
        sys.exit()
    
if __name__ == '__main__':
    main()
