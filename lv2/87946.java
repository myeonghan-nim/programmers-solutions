class Solution {
    public int solution(int k, int[][] dungeons) {
        // 들어갈 수 있는 던전을 고르는 모든 순서를 백트래킹으로 시도하고, 그중 가장 깊이 들어간 던전 수를 답으로 한다.
        // 시간 복잡도: O(n!)
        boolean[] visited = new boolean[dungeons.length];
        return visit(0, k, dungeons, visited);
    }

    public int visit(int depth, int k, int[][] dungeons, boolean[] visited) {
        int best = depth;
        for (int nxt = 0; nxt < dungeons.length; nxt++) {
            if (k >= dungeons[nxt][0] && !visited[nxt]) {
                visited[nxt] = true;
                best = Math.max(best, visit(depth + 1, k - dungeons[nxt][1], dungeons, visited));
                visited[nxt] = false;
            }
        }
        return best;
    }
}
