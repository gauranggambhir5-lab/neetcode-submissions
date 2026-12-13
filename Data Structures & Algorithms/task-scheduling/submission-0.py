class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)

        max_heap = [-cnt for cnt in counts.values()]
        heapq.heapify(max_heap)

        time = 0

        cooldown_queue = deque()

        while max_heap or cooldown_queue:
            time += 1

            if max_heap:
                cnt = 1 + heapq.heappop(max_heap)
                if cnt != 0:
                    cooldown_queue.append([cnt, time + n])

            if cooldown_queue and cooldown_queue[0][1] == time:
                heapq.heappush(max_heap, cooldown_queue.popleft()[0])
        
        return time
        