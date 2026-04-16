import os
import time
import datetime
import  msvcrt

os.system('cls')

date = datetime.datetime.now()

print(date.strftime("%c"))

print(date.strftime("%x"), date.strftime("%X"))

print(date.strftime("%B"), date.strftime("%d"), date.strftime("%Y")) 

tidtime = 0

while True:
    print("Tryck K för att kolla klockan, Tryck T för att starta Tidtagaruret. Tryck X för att avsluta programmet")
    if msvcrt.getwch().lower() == "k":
        clockon = True
        def klocka():
            clock = datetime.datetime.now() #Hämtar tiden som är nu
            print(f"Klockan är {clock.strftime("%X")}. Tryck på X för att avsluta") #Säger att den bara ska printe Timme, Minut, Sekund och printrar på snyggt sätt
            time.sleep(1)
            os.system('cls')
        
        if msvcrt.getwch().lower() == "x":
            clockon = False

        while clockon:
            klocka()  # Loopen för klockan 
            if msvcrt.kbhit(): 
                if msvcrt.getwch().lower() == "x": # Så man kan stänga av
                    clockon = False
                    break
                else: continue

    elif msvcrt.getwch().lower() == "t":
        stopwatchon = True
        start_time = time.time()

        while stopwatchon:
            os.system('cls')
            
            current_time = time.time() # Hämtar nuvarande tid

            elapsed_time = current_time - start_time  # Räknar ut tiden som gått

            if elapsed_time < 0: # Kollar så elapsed_time är ett giltigt värde
                
                elapsed_time = 0 # elapsed_time Är ogiltigt, sätt till 0

            elapsed_time_tuple = time.localtime(elapsed_time) # konverterar elapsed_time till en time tuple

            elapsed_time_formatted = time.strftime("%M:%S", elapsed_time_tuple) # Formaterar med striftme

            print("Tidtagarur:", elapsed_time_formatted) # Printar tidtagaruret
            
            time.sleep(1) # Väntar en sekund

            if msvcrt.kbhit(): # Gör så att klienten kan gå tillbaka
                if msvcrt.getwch().lower() == "x":
                    stopwatchon = False
                    os.system('cls')
                    break
                else: continue

    elif msvcrt.getwch().lower() == "x":
        os.system('cls')
        break
            
    else: 
        print("Du klickade fel") # motverkar error
        time.sleep(3)
        continue

