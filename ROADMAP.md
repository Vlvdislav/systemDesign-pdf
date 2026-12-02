# System Design · образовательная программа

Основа — пользовательское задание и расшифровка видео (0:00–17:41). Время ниже указывает на соответствующую часть видео. **Дополнение** означает тему, которую видео явно не раскрывает либо только подразумевает. Границы томов введены для последовательной сборки и проверки.

| Часть и место в видео | Восстановленная программа | Дополнения к видео |
| --- | --- | --- |
| I · 1:05–3:39 · Том I | Базовое программирование, IP, TCP/UDP, DNS, HTTP/HTTPS, долгоживущие соединения, latency, RTT, bandwidth и throughput. CPU, память, диск, различия профилей доступа. Процессы и потоки, I/O, concurrency, parallelism, синхронизация, race conditions. Алгоритмы, пересечение и объединение множеств, асимптотика. | Явная карта OSI/TCP/IP, версии HTTP и TLS, ARP/NDP/NAT, CPU cache, HDD/SSD, планирование, виртуальная память, deadlock, закон Литтла. |
| II · 3:39–4:17 · Том I | REST, gRPC, GraphQL. Polling, long polling, SSE, WebSocket. Идемпотентность, пагинация, версионирование. Синхронный request/response, timeout, retry, backoff, forward/reverse proxy. | Сквозной дедлайн, полный jitter для повторов (в видео jitter обсуждается в кэше), повтор внешнего эффекта, backpressure подписчиков, доверие к заголовкам прокси. |
| III · 4:17–5:49 · Том II | Реляционные, документные, колоночные, графовые, объектные, временные, wide-column и векторные хранилища. OLAP/OLTP, SQL, индексы и оптимизация, транзакции и изоляция, полнотекстовый и геопоиск, нормализация и денормализация, UUID и Snowflake ID. | Key-value, страницы, B-Tree/B+Tree, LSM, WAL, EXPLAIN, ACID, MVCC, блокировки и разбор аномалий, устройство object storage. |
| IV · 5:49–6:42 · Том II | Local/distributed cache, cache-aside, read-through, write-through, write-behind. TTL, версии, теги, thundering herd, cache penetration, jitter, LRU/LFU/MRU, Cache-Control, ETag, CDN. | Redis, явное различение stampede и avalanche, single-flight и политика устаревших данных. |
| V · 7:24–7:54 · Том II | Vertical/horizontal scaling, stateless/stateful, load balancing L3/L4/L7, алгоритмы, connection pooling, autoscaling. | Rate limiting, узкие места, расчёт ёмкости и контроль очередей. |
| VI · 7:54–9:12 · Том III | Sync/async/semi-sync, single leader/multi-leader/leaderless, Read Your Writes, Monotonic Reads, replication lag, failover, split brain. Горизонтальное и вертикальное partitioning, разделение по range/hash/directory, распределённые запросы и MPP, rebalance/resharding, consistent и rendezvous hashing. | Fencing, безопасная миграция диапазона, измеримые гарантии сессии. |
| VII · 9:12–9:51 · Том III | Очереди и брокеры, at most once/at least once/exactly once, идемпотентность, дедупликация, порядок, DLQ, backpressure, transactional outbox, CDC, batch и stream. | Kafka и RabbitMQ на практике, consumer groups, партиции, transactional inbox, event time и watermark. |
| VIII · 9:51–10:53 · Том III | Partial failure, network partition, CAP и его развитие, strong/eventual consistency, выбор лидера, распределённые блокировки, 2PC, Saga. | Явный PACELC, quorum, consensus, Raft, Paxos, модели согласованности, choreography/orchestration, логические часы и расхождение физических часов. |
| IX · 12:13–12:54 и 16:00 · Том IV | Монолит, SOA, микросервисы, event-driven, CQRS, event sourcing, graceful degradation, fallback, circuit breaker, bulkhead, load shedding, API gateway, service discovery, DDD. | Модульный монолит, hexagonal и clean architecture, эволюция границ домена. |
| X · 12:54–13:37 · Том IV | Observability, логи, метрики, alerting, SLI/SLO/SLA, error budget, load/stress testing, chaos engineering, rolling/blue-green/canary deployment, zero-downtime migration, Docker, Kubernetes, backups. | Distributed tracing, восстановление из резервной копии и DR с RPO/RTO, проверка restore. |
| XI · 13:37–14:15 · Том IV | OWASP Top 10, авторизация, секреты, шифрование, хеширование. | Authentication, OAuth 2.0, OIDC, JWT, threat modeling, защита распределённых взаимодействий. |
| XII · 15:05–16:16 · Том V | Функциональные и нефункциональные требования, latency/throughput/RPS, read/write ratio, оценки трафика, запросов, диска и памяти, CPU-/memory-/I/O-bound, DDD, C4, ADR, RFC; собеседования также в 11:50. | QPS, перцентили, расчёты headroom, архитектурное ревью, эволюция архитектуры. |
| XIII · 16:16–17:10 · Том V | Мессенджер, социальная сеть, видео и стриминг, платёжная и финансовая системы, бронирование, геосервисы, такси, доставка, поиск и распределённые файловые хранилища. | URL Shortener, интернет-магазин, маркетплейс, корзина, остатки, уведомления. Геоинформационная система и банковский ledger выделены в самостоятельные разборы. |

## Термины с исправленным распознаванием

- 3:39–4:17. «JRPC grafQL» → gRPC, GraphQL; повтор «полинг» → polling и long polling; «идим патент на CPI» → идемпотентность API.
- 4:32–5:49. «люночные» → колоночные; «white colм» → wide-column; «OLAB и HTP или TAB» → OLAP и OLTP; «UID и сноak» → UUID и Snowflake ID.
- 5:54–6:31. «cash assite», «WR through», «right behind» → cache-aside, write-through, write-behind; «тиля» → TTL; «Thundering H» → thundering herd.
- 7:47–9:12. «автолиing» → autoscaling; «именно тонное чтение» → monotonic reads; «Foilover, Sprint Brain» → failover, split brain; «Kbase» по контексту и заданию → hash-based; «рындову» → rendezvous hashing.
- 9:19–10:44. «most, at least list ones, exactly ones» → at most once, at least once, exactly once; «deadlter Q» → dead-letter queue; «каптерема» → теорема CAP; «Тупиc» → Two-Phase Commit. PACELC указан как развитие CAP по контексту и заданию.
- 12:30–13:29. «Secures» → CQRS; «IPвея» → API gateway; «Load shading» → load shedding; «houseриing» → chaos engineering; «конеечный deplay» → canary deployment.
- 15:20–16:09. «PS» → RPS; «подкод, как на коленочные расчёты» → back-of-the-envelope estimation; «domain dreamingдизаign» → Domain-Driven Design.

Видео предлагает пройти темы в ширину, затем углубляться по инженерной задаче (10:53–11:42) и перейти к практике проектирования (14:15–15:05). В книге общий маршрут сохраняется, а главы и лабораторные возвращаются к одним и тем же проблемам на новых уровнях.
