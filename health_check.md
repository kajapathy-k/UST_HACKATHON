## 1.Project Description
I need to host a web application in cloud , then i need to maintain continuosly whether the application works good or bad. 
Sometimes the server may crashes due to natural disaster like Earthquake (or) Flood.
If one server is crashed means and i want my application to run on another location and make it as Centralized.

Then the basic goals are ;
 1.Continuous health check :
              check again and again the same original URL , if its the status code is good with (200 OK) , then it is fine.If it does not respond , it is bad.
 2.Primary and secondary (Location) :
            if my web application hosted in cloud crashed in primary Location means , it gets keep running by the help of another server in the secondary Location.

## 2.Execution Program

Run the program : python health_check.py

## 3.Sample Input and Output 

Inputs : 
primary_url="https://www.google.com"
secondary_url="https://www.bing.com"

Outputs :
The primary Server is up.

