import java.util.PriorityQueue;

class Solution {
    public int solution(int[] scoville, int k) {
        // 가장 덜 매운 두 음식을 섞는 일을 최소 힙으로 반복하다가, 가장 작은 값이 k 이상이 되면 섞은 횟수를, 음식이 하나 남았는데도 모자라면 -1을 낸다. 섞은 값이 int를 넘을 수 있어 long으로 담는다.
        // 시간 복잡도: O(n log n)
        PriorityQueue<Long> heap = new PriorityQueue<>();
        for (long s : scoville) {
            heap.offer(s);
        }

        int count = 0;
        while (heap.peek() < k) {
            if (heap.size() < 2) {
                return -1;
            }
            long a = heap.poll();
            long b = heap.poll();
            heap.offer(a + 2L * b);
            count++;
        }
        return count;
    }
}
