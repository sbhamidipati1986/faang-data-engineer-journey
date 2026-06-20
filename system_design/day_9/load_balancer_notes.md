# Load Balancer Notes

## 1. What is a Load Balancer?

A load balancer is a component that distributes incoming traffic across multiple backend servers.

Instead of the client directly calling one server, the client calls the load balancer.

Client
  ↓
Load Balancer
  ↓
Server 1 / Server 2 / Server 3

The client does not know which backend server handled the request.

---

## 2. Why Do We Need a Load Balancer?

A load balancer is used for:

- Scalability
- Availability
- Fault tolerance
- Better performance
- Traffic distribution
- Zero-downtime deployments

If one server cannot handle all traffic, we add more servers and place a load balancer in front.

Without load balancer:

Client → One overloaded server

With load balancer:

Client → Load Balancer → Multiple servers

---

## 3. Main Responsibilities

A load balancer:

- Receives client requests
- Selects a backend server
- Forwards the request
- Checks server health
- Stops sending traffic to unhealthy servers
- Distributes traffic based on an algorithm

---

## 4. Common Load Balancing Algorithms

### Round Robin

Requests are sent one by one to each server.

Example:

Request 1 → Server 1  
Request 2 → Server 2  
Request 3 → Server 3  
Request 4 → Server 1  

Good when all servers have similar capacity.

---

### Least Connections

New request goes to the server with the fewest active connections.

Example:

Server 1 → 100 connections  
Server 2 → 20 connections  
Server 3 → 60 connections  

New request goes to Server 2.

Good for long-running requests.

---

### Weighted Round Robin

Servers with higher capacity get more traffic.

Example:

Server 1 weight = 5  
Server 2 weight = 2  
Server 3 weight = 1  

Server 1 receives more requests.

Useful when servers are not equal.

---

### IP Hash

Same client IP is routed to the same backend server.

Useful for sticky sessions.

Example:

User A → Server 2 always  
User B → Server 1 always  

---

## 5. Health Checks

A load balancer checks whether backend servers are healthy.

If a server fails, the load balancer removes it from rotation.

Example:

Server 1 → healthy  
Server 2 → unhealthy  
Server 3 → healthy  

Traffic goes only to Server 1 and Server 3.

---

## 6. Passive vs Active Health Checks

### Passive Health Check

The load balancer detects failure when a real request fails.

Example:

LB sends request to Server 2  
Connection fails  
LB marks Server 2 as failed temporarily  

---

### Active Health Check

The load balancer periodically checks a health endpoint.

Example:

LB → Server 1 /health  
LB → Server 2 /health  
LB → Server 3 /health  

If `/health` does not return success, that server is removed from rotation.

Production systems usually prefer active health checks.

---

## 7. L4 Load Balancer

Layer 4 load balancer works at the transport layer.

It uses:

- IP address
- Port
- TCP/UDP

Example:

Client → LB → 10.0.0.5:443

It does not understand HTTP paths or headers.

Used for:

- TCP traffic
- Database traffic
- High-performance routing

Example tools:

- HAProxy
- AWS NLB
- Azure Load Balancer

---

## 8. L7 Load Balancer

Layer 7 load balancer works at the application layer.

It understands HTTP/HTTPS.

It can route based on:

- URL path
- Hostname
- Headers
- Cookies
- HTTP method

Example:

/orders   → order-service  
/payments → payment-service  
/users    → user-service  

Used for:

- Web applications
- APIs
- Microservices

Example tools:

- Nginx
- Envoy
- AWS ALB
- Azure Application Gateway

---

## 9. Load Balancer vs API Gateway

Load balancer distributes traffic across backend servers.

API Gateway manages API-level concerns.

Load Balancer:

- Traffic distribution
- Health checks
- Failover
- Scalability

API Gateway:

- Authentication
- Authorization
- Rate limiting
- API versioning
- Request validation
- Routing by API rules

Simple difference:

Load Balancer = Which server should handle this request?  
API Gateway = Is this API request allowed and how should it be processed?

---

## 10. Load Balancer and Availability

Load balancers improve availability.

If one backend server fails, traffic goes to other healthy servers.

Example:

Before failure:

LB → Server 1 / Server 2 / Server 3

After Server 2 fails:

LB → Server 1 / Server 3

The system continues working.

---

## 11. Load Balancer and Scalability

Load balancers help horizontal scaling.

Horizontal scaling means adding more servers.

Example:

Before:

LB → Server 1 / Server 2

After scaling:

LB → Server 1 / Server 2 / Server 3 / Server 4

More servers = more capacity.

---

## 12. Load Balancer and Consistency

A load balancer does not directly guarantee consistency.

Consistency is mainly handled by:

- Database transactions
- Replication strategy
- Cache invalidation
- Read/write routing
- Event ordering

Load balancer mainly helps:

- Availability
- Scalability
- Fault tolerance

Correct statement:

Load balancers improve availability and scalability. Consistency is controlled by backend data architecture.

---

## 13. Sticky Sessions

Sticky session means the same user is routed to the same backend server.

Example:

User A → Server 1  
User A → Server 1  
User A → Server 1  

This is useful when session data is stored in server memory.

But sticky sessions reduce flexibility.

Better modern design:

- Keep application servers stateless
- Store session data in Redis, database, or shared cache

---

## 14. Stateless Backend

A stateless backend does not store user-specific state only inside one server.

Any backend server can handle any request.

Good design:

Client → LB → Any app server → Shared Redis/DB

Benefits:

- Easier scaling
- Easier failover
- No dependency on one server
- Better load balancing

---

## 15. Load Balancer as Single Point of Failure

If there is only one load balancer, it can become a single point of failure.

Bad design:

Client → One Load Balancer → Servers

If the load balancer fails, the system fails.

Better design:

Client
  ↓
DNS / Virtual IP
  ↓
LB1 / LB2
  ↓
Backend servers

Production systems use multiple load balancers for high availability.

---

## 16. Active-Active vs Active-Passive

### Active-Active

Multiple load balancers handle traffic at the same time.

Traffic → LB1  
Traffic → LB2  

Benefits:

- Better resource usage
- Higher throughput
- Better availability

---

### Active-Passive

One load balancer handles traffic. Another waits as backup.

Active → LB1  
Standby → LB2  

If LB1 fails, LB2 takes over.

---

## 17. Software, Hardware, and Cloud Load Balancers

### Software Load Balancer

Examples:

- Nginx
- HAProxy
- Envoy
- Traefik

### Hardware Load Balancer

Examples:

- F5 BIG-IP
- Citrix ADC
- A10 Networks

### Cloud Load Balancer

Examples:

- AWS ALB
- AWS NLB
- Azure Load Balancer
- Azure Application Gateway
- GCP Cloud Load Balancing

---

## 18. Load Balancer for Databases

For databases, load balancing must be careful.

Correct PostgreSQL pattern:

Writes → Primary DB  
Reads  → Read replicas through load balancer  

Do not send writes randomly to replicas.

Replicas are usually read-only.

Good architecture:

Application
  ↓
Writes → Primary DB
Reads  → DB Load Balancer → Replica 1 / Replica 2

---

## 19. PostgreSQL Load Balancing

PostgreSQL uses TCP, not HTTP.

So database load balancing is usually Layer 4.

Common tools:

- HAProxy
- PgBouncer
- Pgpool-II

Important:

- Write traffic goes to primary
- Read traffic can go to replicas
- Replication lag must be considered

---

## 20. Replication Lag

Replication lag means replicas may be slightly behind the primary.

Example:

User writes new order to primary.

Primary shows:

Order status = SHIPPED

Replica may still show:

Order status = PROCESSING

This happens because replication takes time.

So for critical reads after writes, read from primary.

---

## 21. Read-Your-Writes

Read-your-writes means after a user writes data, their immediate read should show the updated data.

To support this:

- Route writes to primary
- Route immediate follow-up reads to primary
- Later reads can go to replicas

This avoids stale reads.

---

## 22. Load Balancer in Microservices

In microservices, load balancer can route traffic to different service replicas.

Example:

Client
  ↓
Load Balancer
  ↓
order-service-1 / order-service-2 / order-service-3

For path-based routing:

/orders   → order-service  
/payments → payment-service  
/users    → user-service  

This is usually L7 routing.

---

## 23. Load Balancer in Kubernetes

In Kubernetes, load balancing can happen through:

- Service
- Ingress
- Ingress Controller
- Service Mesh

Examples:

- Kubernetes Service balances traffic across pods
- Ingress routes external HTTP traffic
- Envoy/Istio can handle advanced routing

---

## 24. Common Interview Answer

A load balancer distributes incoming traffic across multiple backend servers. It improves scalability, availability, and fault tolerance by routing requests only to healthy instances. It can use algorithms like round robin, least connections, weighted routing, or IP hash. L4 load balancers route based on IP and port, while L7 load balancers can route based on HTTP paths, headers, and hostnames.

---

## 25. Interview Example

Question:

How do you design a highly available API?

Answer:

I would place a load balancer in front of multiple stateless application servers. The load balancer would perform health checks and route traffic only to healthy instances. Backend services would store state externally in Redis or a database. To avoid the load balancer becoming a single point of failure, I would deploy multiple load balancers in active-active or active-passive mode.

---

## 26. Key Memory Points

- Load balancer distributes traffic.
- It improves availability and scalability.
- It does not directly guarantee consistency.
- Health checks remove bad servers from rotation.
- L4 uses IP and port.
- L7 understands HTTP.
- Round robin is the default/simple algorithm.
- Least connections is useful for long-running requests.
- Sticky sessions are useful but not ideal.
- Stateless services are better for scaling.
- Database writes should go to primary.
- Database reads can go to replicas.
- Replication lag must be handled carefully.
