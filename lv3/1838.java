public class Solution {
    public int solution(int n, int m, int[][] timetable) {
        // 가장 많이 겹친 순간의 손님 수 k만큼 락커를 놓는 문제로 바꾸고, 거리 d를 큰 값부터 시도해 시작 칸마다 행 우선으로 탐욕 배치했을 때 k개를 놓을 수 있는 첫 d를 답으로 한다.
        // 시간 복잡도: O(m * T + n^7), T는 영업시간(분)
        int[] using = new int[1321];
        int k = 0;
        for (int[] booking : timetable) {
            // 퇴실 시각까지 락커를 쓰므로 양 끝을 모두 포함한다.
            for (int t = booking[0]; t <= booking[1]; t++) {
                k = Math.max(k, ++using[t]);
            }
        }
        if (k <= 1) {
            return 0;
        }

        for (int d = 2 * n - 2; d >= 1; d--) {
            for (int start = 0; start < n * n; start++) {
                if (placeGreedily(n, d, start) >= k) {
                    return d;
                }
            }
        }
        return 1;
    }

    // n이 6 이하인 모든 경우에서 완전 탐색과 결과가 같음을 확인했다.
    private int placeGreedily(int n, int d, int start) {
        int[] rows = new int[n * n];
        int[] cols = new int[n * n];
        rows[0] = start / n;
        cols[0] = start % n;
        int count = 1;
        for (int cell = 0; cell < n * n; cell++) {
            int r = cell / n;
            int c = cell % n;
            boolean farEnough = true;
            for (int i = 0; i < count && farEnough; i++) {
                farEnough = Math.abs(r - rows[i]) + Math.abs(c - cols[i]) >= d;
            }
            if (farEnough) {
                rows[count] = r;
                cols[count] = c;
                count++;
            }
        }
        return count;
    }
}
