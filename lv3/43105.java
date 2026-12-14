public class Solution {
    public int solution(int[][] triangle) {
        // 아래에서 위로 올라가며 각 칸에 바로 아래 두 칸 중 큰 값을 더하면, 꼭대기 칸에 경로 합의 최댓값이 남는다.
        // 시간 복잡도: O(n^2)
        int n = triangle.length;
        for (int i = n - 2; i >= 0; i--) {
            for (int j = 0; j <= i; j++) {
                triangle[i][j] += Math.max(triangle[i + 1][j], triangle[i + 1][j + 1]);
            }
        }
        return triangle[0][0];
    }
}
