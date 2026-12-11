import java.util.Arrays;

public class Solution {
    public int[] solution(int m, int n, int s, int[][] time_map) {
        // 걸음 수 d마다 "d걸음 만에 각 칸에 도착하는 최소 대화 시간"을 한 층씩 넓힌다. 처음으로 도착점에 닿는 층이 가장 짧은 경로이고, 그 층의 값이 그중 최소 대화 시간이다.
        // 시간 복잡도: O((mn)^2)
        // 대화 시간은 음수가 아니라서 가장 짧은 경로는 같은 칸을 두 번 지나지 않으므로 층은 mn개를 넘지 않는다.
        final long INF = Long.MAX_VALUE;
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};

        long[][] cur = new long[m][n];
        for (long[] row : cur) {
            Arrays.fill(row, INF);
        }
        cur[0][0] = 0;

        for (int d = 0; ; d++) {
            if (cur[m - 1][n - 1] != INF) {
                return new int[] {d, (int) cur[m - 1][n - 1]};
            }
            long[][] next = new long[m][n];
            for (long[] row : next) {
                Arrays.fill(row, INF);
            }
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    if (cur[r][c] == INF) {
                        continue;
                    }
                    for (int k = 0; k < 4; k++) {
                        int nr = r + dr[k];
                        int nc = c + dc[k];
                        if (nr < 0 || nr >= m || nc < 0 || nc >= n || time_map[nr][nc] == -1) {
                            continue;
                        }
                        // t가 2^31-1까지라 합은 int를 넘을 수 있다.
                        long talk = cur[r][c] + time_map[nr][nc];
                        if (talk <= s && talk < next[nr][nc]) {
                            next[nr][nc] = talk;
                        }
                    }
                }
            }
            cur = next;
        }
    }
}
