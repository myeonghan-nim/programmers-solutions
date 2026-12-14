import java.util.*;

class Solution {
    public int solution(String begin, String target, String[] words) {
        // 한 글자만 다른 단어끼리 이동할 수 있다고 보고, begin에서 너비 우선 탐색으로 각 단어까지의 최소 변환 횟수를 구한다. target이 words에 없거나 닿지 못하면 0이다.
        // 시간 복잡도: O(V^2 * L) (V = 단어 수, L = 단어 길이)
        int[] route = new int[words.length];
        ArrayDeque<int[]> q = new ArrayDeque<>();

        int found = -1;
        for (int i = 0; i < words.length; i++) {
            if (words[i].equals(target)) {
                found = i;
            }
            if (oneDiff(begin, words[i])) {
                q.offer(new int[] { i, 1 });
                route[i] = 1;
            }
        }
        if (found == -1) {
            return 0;
        }

        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int idx = cur[0];
            int cnt = cur[1];
            for (int nxt = 0; nxt < words.length; nxt++) {
                if (!words[idx].equals(words[nxt]) && oneDiff(words[idx], words[nxt]) && route[nxt] == 0) {
                    q.offer(new int[] { nxt, cnt + 1 });
                    route[nxt] = cnt + 1;
                }
            }
        }

        return route[found];
    }

    public boolean oneDiff(String a, String b) {
        int diff = 0;
        for (int i = 0; i < a.length(); i++) {
            if (a.charAt(i) != b.charAt(i)) {
                diff++;
            }
        }
        return diff == 1;
    }
}
