import urllib.request
import time

primary_url="https://www.google.com"
secondary_url="https://www.bing.com"

while True:
    print('\nChecking primary server..')
    try:
        urllib.request.urlopen(primary_url,timeout=5)
        print('The Primary server is up')
    except:
        print("\nPrimary server is down")
        print("\nChecking secondary server..")

        try:
            urllib.request.urlopen(secondary_url,timeout=5)
            print('The Secondary server is up')
        except:
            print("Both server is down")
    time.sleep(10)

