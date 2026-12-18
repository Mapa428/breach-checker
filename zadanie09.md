## Zadaniw 1
log_attempts_total{found="true"} 5.0
log_attempts_total{found="false"} 1.0


Grafana (Table view): found="true" = 5, found="false" = 1

hash_prefix w metryce to trwały zapis w Prometheusie, które początki skrótów sprawdzano i ile razy. To dane o hasłach użytkowników,  5hasel  znaków SHA-1 daloby odpowiedz
Liczba szeregów czasowych (kardynalność): każda unikalna wartość etykiety to osobny szereg w Prometheusie. found ma 2 wartości, hash_prefix ma 16 do 5 czyli milion co zapcha pamięć i dysk

## zadanie 2
log-1  | log: {'time': '2026-12-17T08:18:16+00:00', 'hash_prefix': '7c4a8', 'found': True}

Sam test dymny odpowiedzi tego nie wykryje Dopiero sprawdzenie logu usługi log potwierdza że opublikowany obraz log działa, że backend potrafi się z nim połączyć i że cała ścieżka backend  log działa.

## zadanie 3
1. cache=miss, wynik z bazy, zapisany w Redisie
curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d "{\"hash\":\"bc45408273d7e1914b741c3407b0b559764f7876\"}" 
{
  "found": false
}
2. po dodaniu do bazy prrzez drugie sprawdzenie dalej jest false. cache=hit, nieaktualny wynik z Redisa
url -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d "{\"hash\":\"bc45408273d7e1914b741c3407b0b559764f7876\"}"
{
  "found": false
}
3. sprawdzam TTl
mateusz@MacBook-Pro-Mateusz-3 breach-checker % docker compose exec redis redis-cli TTL bc45408273d7e1914b741c3407b0b559764f7876
(integer) 129
                 I usuwam 
docker compose exec redis redis-cli DEL bc45408273d7e1914b741c3407b0b559764f7876 
(integer) 1
4. Sprawdzam po usunieciu, cache=miss, świeży wynik z bazy
mateusz@MacBook-Pro-Mateusz-3 breach-checker % curl -s -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d "{\"hash\":\"bc45408273d7e1914b741c3407b0b559764f7876\"}"
{
  "found": true
}
5. Zatrzymuje redisa i pytam z bazy 
mateusz@MacBook-Pro-Mateusz-3 breach-checker % curl -s -w " czas: %{time_total}s\n" -X POST http://localhost:8080/api/check -H "Content-Type: application/json" -d "{\"hash\":\"bc45408273d7e1914b741c3407b0b559764f7876\"}" 
{
  "found": true
}
                I sprawdzam w logach 
mateusz@MacBook-Pro-Mateusz-3 breach-checker % docker compose logs backend --tail 15 | grep "check: hash="
backend-1  | check: hash=bc454... cache=niedostępny

Z tego wynika, ze cache przyspiesza odpowiedzi, ale może być nieaktualny, więc trzeba albo go czyścić przy zmianach, albo trzymać dane krótko, a jego awaria nie może psuć aplikacji.