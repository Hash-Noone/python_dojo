# Explanation: Drill 17 — LFU Cache
By maintaining frequency-keyed `OrderedDict` buckets and tracking `self.min_freq`, we can locate and evict the lowest frequency element in $O(1)$ without searching.
