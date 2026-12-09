public class Solution {
    public String solution(int m, int n, String[] board) {
        // 타일을 지우면 다른 타일의 경로가 막히는 일은 없으므로, 지금 지울 수 있는 타일 중 알파벳이 가장 앞선 것을 지우는 탐욕이 사전순 최소 답을 만든다.
        // 시간 복잡도: O(26^2 * (m + n))
        char[][] grid = new char[m][];
        for (int r = 0; r < m; r++) {
            grid[r] = board[r].toCharArray();
        }

        int[][] tiles = new int[26][];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (Character.isUpperCase(grid[r][c])) {
                    int t = grid[r][c] - 'A';
                    if (tiles[t] == null) {
                        tiles[t] = new int[] {r, c, 0, 0};
                    } else {
                        tiles[t][2] = r;
                        tiles[t][3] = c;
                    }
                }
            }
        }

        StringBuilder answer = new StringBuilder();
        boolean removed = true;
        while (removed) {
            removed = false;
            for (int t = 0; t < 26; t++) {
                if (tiles[t] != null && connected(grid, tiles[t])) {
                    grid[tiles[t][0]][tiles[t][1]] = '.';
                    grid[tiles[t][2]][tiles[t][3]] = '.';
                    tiles[t] = null;
                    answer.append((char) ('A' + t));
                    removed = true;
                    break;
                }
            }
        }

        for (int[] tile : tiles) {
            if (tile != null) {
                return "IMPOSSIBLE";
            }
        }
        return answer.toString();
    }

    // 한 번 꺾이는 경로의 꺾이는 점은 (r1, c2)와 (r2, c1) 둘뿐이다.
    private boolean connected(char[][] grid, int[] tile) {
        int r1 = tile[0], c1 = tile[1], r2 = tile[2], c2 = tile[3];
        if (r1 == r2) {
            return rowClear(grid, r1, c1, c2);
        }
        if (c1 == c2) {
            return colClear(grid, c1, r1, r2);
        }
        return grid[r1][c2] == '.' && rowClear(grid, r1, c1, c2) && colClear(grid, c2, r1, r2)
                || grid[r2][c1] == '.' && colClear(grid, c1, r1, r2) && rowClear(grid, r2, c1, c2);
    }

    // 양 끝 칸은 빼고 그 사이 칸이 모두 비어 있는지 본다.
    private boolean rowClear(char[][] grid, int r, int a, int b) {
        for (int c = Math.min(a, b) + 1; c < Math.max(a, b); c++) {
            if (grid[r][c] != '.') {
                return false;
            }
        }
        return true;
    }

    private boolean colClear(char[][] grid, int c, int a, int b) {
        for (int r = Math.min(a, b) + 1; r < Math.max(a, b); r++) {
            if (grid[r][c] != '.') {
                return false;
            }
        }
        return true;
    }
}
