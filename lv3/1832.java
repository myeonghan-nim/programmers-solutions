public class Solution {
    private static final int MOD = 20170805;

    public int solution(int m, int n, int[][] cityMap) {
        // 칸마다 왼쪽에서 들어온 경로 수와 위에서 들어온 경로 수를 따로 센다. 회전 금지 칸(2)에서는 들어온 방향 그대로만 나갈 수 있기 때문이다.
        // 시간 복잡도: O(m * n)
        int[][] fromLeft = new int[m][n];
        int[][] fromTop = new int[m][n];
        fromLeft[0][0] = 1;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (cityMap[i][j] == 1 || i == 0 && j == 0) {
                    continue;
                }
                if (j > 0) {
                    int turned = cityMap[i][j - 1] == 2 ? 0 : fromTop[i][j - 1];
                    fromLeft[i][j] = (fromLeft[i][j - 1] + turned) % MOD;
                }
                if (i > 0) {
                    int turned = cityMap[i - 1][j] == 2 ? 0 : fromLeft[i - 1][j];
                    fromTop[i][j] = (fromTop[i - 1][j] + turned) % MOD;
                }
            }
        }
        return (fromLeft[m - 1][n - 1] + fromTop[m - 1][n - 1]) % MOD;
    }
}
