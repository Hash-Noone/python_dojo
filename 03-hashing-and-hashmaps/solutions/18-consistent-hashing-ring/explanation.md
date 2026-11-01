# Explanation: Drill 18 — Consistent Hashing
Virtual replicas (`server#replica_i`) prevent hot spots by scattering each physical machine evenly across the ring. Binary search (`bisect`) guarantees $O(\log(N \times R))$ lookups.
