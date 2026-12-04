import java.util.ArrayDeque;

public class Solution {
    public int[] solution(int m, int n, int[][] picture) {
        // 색이 칠해진 칸(0이 아닌 칸) 중 아직 방문하지 않은 칸을 만날 때마다 BFS로 같은 색으로 이어진 칸을 모두 방문하며 넓이를 센다.
        // 시간 복잡도: O(m * n)
        boolean[][] visited = new boolean[m][n];
        int[] dr = { 1, -1, 0, 0 };
        int[] dc = { 0, 0, 1, -1 };

        int areaCount = 0;
        int maxArea = 0;
        ArrayDeque<int[]> queue = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (picture[r][c] == 0 || visited[r][c]) {
                    continue;
                }

                areaCount++;
                int area = 0;
                visited[r][c] = true;
                queue.offer(new int[] { r, c });
                while (!queue.isEmpty()) {
                    int[] cur = queue.poll();
                    area++;
                    for (int i = 0; i < 4; i++) {
                        int nr = cur[0] + dr[i];
                        int nc = cur[1] + dc[i];
                        if (0 <= nr && nr < m && 0 <= nc && nc < n && !visited[nr][nc]
                                && picture[nr][nc] == picture[r][c]) {
                            visited[nr][nc] = true;
                            queue.offer(new int[] { nr, nc });
                        }
                    }
                }
                maxArea = Math.max(maxArea, area);
            }
        }

        return new int[] { areaCount, maxArea };
    }
}
