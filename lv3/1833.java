import java.util.Arrays;

public class Solution {
    public int solution(int n, int[][] data) {
        // x좌표 순으로 정렬하고 각 쐐기 i에서 오른쪽으로 x가 같은 묶음씩 훑는다. 지나온 쐐기 중 y가 i보다 큰 것의 최솟값과 작은 것의 최댓값만 알면 텐트 안에 쐐기가 들어오는지 판단할 수 있다.
        // 시간 복잡도: O(n^2)
        Arrays.sort(data, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(a[1], b[1]));

        int answer = 0;
        for (int i = 0; i < n; i++) {
            int y = data[i][1];
            int lo = -1;
            int hi = Integer.MAX_VALUE;
            int start = i + 1;
            // x가 같은 쐐기와는 넓이가 0이라 텐트를 칠 수 없다.
            while (start < n && data[start][0] == data[i][0]) {
                start++;
            }

            while (start < n) {
                int end = start;
                while (end < n && data[end][0] == data[start][0]) {
                    end++;
                }
                // 같은 x 묶음 안의 쐐기는 서로의 텐트 경계에 놓이므로, 묶음을 모두 판단한 뒤에 경계값을 좁힌다.
                for (int j = start; j < end; j++) {
                    int yj = data[j][1];
                    if (y < yj && yj <= hi || lo <= yj && yj < y) {
                        answer++;
                    }
                }
                for (int j = start; j < end; j++) {
                    int yj = data[j][1];
                    if (y < yj && yj < hi) {
                        hi = yj;
                    } else if (lo < yj && yj < y) {
                        lo = yj;
                    }
                }
                start = end;
            }
        }
        return answer;
    }
}
