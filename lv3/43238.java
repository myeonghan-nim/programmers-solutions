class Solution {
    public long solution(int n, int[] times) {
        // "시간 T 안에 n명을 심사할 수 있는가?"는 T가 클수록 참이 되므로, 가능한 최소 T를 이분 탐색으로 찾는다. T 동안 심사 가능한 인원은 심사관마다 T / (심사 시간)의 합이다.
        // 시간 복잡도: O(len(times) * log(min(times) * n))
        long minTime = 1000000001;
        for (long t : times) {
            minTime = Math.min(minTime, t);
        }

        long lo = 1;
        long hi = minTime * n * 1L;

        while (lo < hi) {
            long mid = (lo + hi) / 2;
            long done = 0;
            for (long t : times) {
                done += mid / t;
            }
            if (done >= n) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }

        return lo;
    }
}
