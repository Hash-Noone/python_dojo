# Drill 18: Consistent Hashing Ring 🌐

## Purpose
Build a distributed consistent hashing ring with virtual nodes used in systems like DynamoDB, Cassandra, and Memcached.

---

## Mental Model
In distributed systems, naive modulo hashing `hash(key) % N` breaks when nodes are added or removed (almost all keys must move).
**Consistent Hashing** maps both servers and data keys onto a $360^\circ$ integer ring ($0$ to $2^{32}-1$). A key is assigned to the nearest server clockwise. When a server joins or leaves, only $1/N$ of keys are moved!
