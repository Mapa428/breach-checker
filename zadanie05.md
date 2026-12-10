## zadanie 1
[+] up 6/6
 ✔ Image breach-checker-frontend       Built                                         9.9s
 ✔ Image breach-checker-backend        Built                                         9.9s
 ✔ Network breach-checker_default      Created                                       0.0s
 ✔ Container breach-checker-db-1       Healthy                                       5.7s
 ✔ Container breach-checker-backend-1  Healthy                                      11.2s
 ✔ Container breach-checker-frontend-1 Started                                      11.2s
mateusz@MacBook-Pro-Mateusz-3 breach-checker % docker compose ps
NAME                        IMAGE                     COMMAND                  SERVICE CREATED          STATUS                    PORTS
breach-checker-backend-1    breach-checker-backend    "python app.py"          backend 21 seconds ago   Up 15 seconds (healthy)   5000/tcp
breach-checker-db-1         postgres:16-alpine        "docker-entrypoint.s…"   db 21 seconds ago   Up 21 seconds (healthy)   5432/tcp
breach-checker-frontend-1   breach-checker-frontend   "/docker-entrypoint.…"   frontend 21 seconds ago   Up 9 seconds              0.0.0.0:8080->80/tcp, [::]:8080->80/tcp

## zadanie 2
Po insercie: 
curl -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}

Po up i down bez v: 
curl -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":true}

Po down -v i up:
curl -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d '{"hash":"bc45408273d7e1914b741c3407b0b559764f7876"}'
{"found":false}


## zadanie 3
compose ps: 
mateusz@MacBook-Pro-Mateusz-3 breach-checker % docker compose ps
NAME                        IMAGE                     COMMAND                  SERVICE CREATED          STATUS                    PORTS
breach-checker-backend-1    breach-checker-backend    "python app.py"          backend 4 minutes ago    Up 4 minutes (healthy)    5000/tcp
breach-checker-backend-2    breach-checker-backend    "python app.py"          backend 20 seconds ago   Up 19 seconds (healthy)   5000/tcp
breach-checker-backend-3    breach-checker-backend    "python app.py"          backend 20 seconds ago   Up 19 seconds (healthy)   5000/tcp
breach-checker-db-1         postgres:16-alpine        "docker-entrypoint.s…"   db 4 minutes ago    Up 4 minutes (healthy)    5432/tcp
breach-checker-frontend-1   breach-checker-frontend   "/docker-entrypoint.…"   frontend 4 minutes ago    Up 4 minutes              0.0.0.0:8080->80/tcp, [::]:8080->80/tcp


nslookup backendu: 
mateusz@MacBook-Pro-Mateusz-3 breach-checker % docker compose exec frontend nslookup backend
Server:         127.0.0.11
Address:        127.0.0.11:53

Non-authoritative answer:
Name:   backend
Address: 172.19.0.6
Name:   backend
Address: 172.19.0.3
Name:   backend
Address: 172.19.0.5


Przed restartem forntendu jedynie backend1 obsluguje odpytywanie: 
backend-1  | 172.19.0.4 - - [19/Nov/2026 07:54:58] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=bc454...
backend-1  | 172.19.0.4 - - [19/Nov/2026 07:54:58] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=bc454...
backend-1  | 172.19.0.4 - - [19/Nov/2026 07:54:58] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=bc454...
backend-1  | 172.19.0.4 - - [19/Nov/2026 07:54:58] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=bc454...

Po restarcie forntendu:
backend-2  | 172.19.0.4 - - [19/Nov/2026 07:56:35] "POST /check HTTP/1.1" 200 -
backend-2  | check: hash=bc454...
backend-2  | 172.19.0.4 - - [19/Nov/2026 07:56:35] "POST /check HTTP/1.1" 200 -
backend-2  | check: hash=bc454...
//dzieja sie helth checki pozostalych kontenerow
backend-1  | 172.19.0.4 - - [19/Nov/2026 07:54:58] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=bc454...
backend-1  | 172.19.0.4 - - [19/Nov/2026 07:54:58] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=bc454...
backend-1  | 172.19.0.4 - - [19/Nov/2026 07:54:58] "POST /check HTTP/1.1" 200 -
backend-1  | check: hash=bc454...
\\ jeszcze pozostalem odpytywanie zdrowia 
backend-3  | 172.19.0.4 - - [19/Nov/2026 07:56:35] "POST /check HTTP/1.1" 200 -