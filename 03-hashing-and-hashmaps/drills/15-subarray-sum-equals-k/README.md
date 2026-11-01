# Drill 15: Subarray Sum Equals K (Prefix Sum Map) ➕

## Purpose
Count total continuous subarrays summing to target $k$ in $O(n)$ time using prefix-sum frequency mapping.

---

## Mental Model
The sum of subarray from index $j$ to $i$ is:
$$\text{sum}(j \dots i) = \text{prefix\_sum}[i] - \text{prefix\_sum}[j-1] = k$$
Therefore:
$$\text{prefix\_sum}[j-1] = \text{prefix\_sum}[i] - k$$
As we compute running sums, we query a hash map: *how many times have we previously seen a prefix sum equal to `running_sum - k`?*
