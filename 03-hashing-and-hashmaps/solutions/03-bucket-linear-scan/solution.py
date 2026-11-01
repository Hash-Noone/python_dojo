"""
Solution for Drill 03: Bucket Linear Scan
"""

def bucket_get(bucket: list, key: str) -> tuple[bool, any]:
    if not isinstance(bucket, list) or not isinstance(key, str):
        raise TypeError("Invalid bucket or key type")
    for k, v in bucket:
        if k == key:
            return (True, v)
    return (False, None)

def bucket_put(bucket: list, key: str, value: any) -> bool:
    if not isinstance(bucket, list) or not isinstance(key, str):
        raise TypeError("Invalid bucket or key type")
    for i in range(len(bucket)):
        if bucket[i][0] == key:
            bucket[i] = (key, value)
            return False
    bucket.append((key, value))
    return True

def bucket_delete(bucket: list, key: str) -> bool:
    if not isinstance(bucket, list) or not isinstance(key, str):
        raise TypeError("Invalid bucket or key type")
    for i in range(len(bucket)):
        if bucket[i][0] == key:
            del bucket[i]
            return True
    return False
