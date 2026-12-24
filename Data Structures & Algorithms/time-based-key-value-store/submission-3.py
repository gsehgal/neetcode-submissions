class TimeMap:

    def __init__(self):
        self.store=defaultdict(list)
    

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value,timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        values=self.store[key]

        left=0
        right=len(values)-1
        result=""
        while left<=right:
            mid=(left+right) // 2
            if timestamp == values[mid][1]:
                return values[mid][0]
            elif timestamp < values[mid][1]:
                right=mid-1
            else:
                result=values[mid][0]
                left=mid+1
        return result
                
                

