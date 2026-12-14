public class Solution {
    public int solution(int[] numbers, int target) {
        // 숫자마다 더하거나 빼는 두 갈래를 모두 따라가(깊이 우선 탐색) 끝까지 간 결과가 target인 경우를 센다.
        // 시간 복잡도: O(2^n)
        return dfs(0, 0, numbers, target);
    }

    public int dfs(int i, int cur, int[] numbers, int target) {
        if (i == numbers.length) {
            return cur == target ? 1 : 0;
        }
        return dfs(i + 1, cur + numbers[i], numbers, target) + dfs(i + 1, cur - numbers[i], numbers, target);
    }
}
