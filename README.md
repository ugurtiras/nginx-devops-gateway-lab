# NGINX DevOps Gateway Lab

## **This repository is a hands-on NGINX learning and demonstration project**

It is designed to :
    * Prove practical NGINX knowledge
    * Serve as a growing reference project
    * Demonstrate how NGINX is used in real production systems

This project starts with load balancing and will later include other NGINX features.

---
### Why this repository exists
 NGINX is often learned by copying configs.

This project focuses on:
    * Understanding NGINX behavior 
    * Observing real runtime effects 
    * Debugging and real testing

The goal is not only to use NGINX but to understand how and why it works.

### Architecture Overview
    * NGINX acts as a gateway 
    * Backend services run in isolated containers
    * Service discovery is handled via Docker internal DNS
    * This setup reflects real-world microservice architectures

---

### Current Features
#### Reverse Proxy 
    * NGINX receives all client 
    * Requests are forwarded to backend services

#### Load Balancing 
    * Backend services are grouped using an upstream 
    * Default Round-Robin strategy is used 
    * Load balancing is connection-based , ** not request-based **

---
## Important NGINX Behavior 
NGINX selects a backend when a connection is established.

If a client:
    * reuses the same TCP connection (keep-alive),
    * requests may continue to go to the same backend.

This explains why:
    * repeated requests may hit the same service,
    * even when multiple backends are configured.

This project demonstrates this behavior explicity.

---
## Observability

To make backend selection visible , NGINX adds a response header:
    X-Upstream: app:8001

This allows:
    * easy debugging 
    * clear demonstration of load balancing behavior

---
### Running the project 

**Requirements**
    * Docker 
    * docker-compose

## Start
```bash
 docker-compose up --build
```
NGINX will be available at :
    * http://localhost


### Common Pitfall: Load Balancing Appears Not to Work

While testing the load balancer using `curl`, requests may appear to always hit the same backend:

```bash
curl http://localhost
curl http://localhost
```
This behavior can be confusing at first ,but it is expected behavior.

#### Why does this happen ?
    * curl uses HTTP/1.1 by default
    * HTTP/1.1 keeps the TCP connecitons alive (keep-alive)
    * NGINX selects a backend per connection, not per request
    * As long as the same connection is reused, traffic is routed to the same backend

#### How to properly test round-robin behavior 

Force curl to open a new connections for each request:
``` bash
    curl --http1.0 http://localhost
```
**Run the command multiple times and observe that requests are now distributed across different backends.**

---
## What this project demonstrates 
    * Reverse proxy fundamentals
    * Connection-based load balancing
    * Docker networking and service discovery
    * NGINX configuration structure
    * Debugging real NGINX issues
    * Difference between connections and requests

---
## Future Extensions

This is intentionally designed to grow.

Planned additions:
    * Health checks and failover
    * Different load balancing strategies
    * Rate limiting
    * Security headers 
    * Logging and monitoring








