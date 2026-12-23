class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        time=0
        n=len(tickets)
        for i in range(0,n):
            if i<=k:
                time+=min(tickets[i],tickets[k])
            else:
                time+=min(tickets[k]-1,tickets[i])
        return time
        