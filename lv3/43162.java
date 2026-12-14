import java.util.*;

class Solution {
    public int solution(int n, int[][] computers) {
        // 방문 안 한 컴퓨터에서 출발해 연결된 컴퓨터를 너비 우선 탐색으로 모두 방문하는 일을 반복한다. 새로 출발한 횟수가 곧 네트워크(연결된 덩어리) 개수다.
        // 시간 복잡도: O(n^2)
        boolean[] visited = new boolean[n];
        int answer = 0;
        for (int i = 0; i < n; i++) {
            if (visited[i]) {
                continue;
            }
            answer++;
            ArrayDeque<Integer> queue = new ArrayDeque<>();
            queue.offer(i);
            visited[i] = true;
            while (!queue.isEmpty()) {
                int cur = queue.poll();
                for (int nxt = 0; nxt < n; nxt++) {
                    if (computers[cur][nxt] == 1 && !visited[nxt]) {
                        visited[nxt] = true;
                        queue.offer(nxt);
                    }
                }
            }
        }
        return answer;
    }
}
