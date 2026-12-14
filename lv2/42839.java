import java.util.*;

class Solution {
    public int solution(String numbers) {
        // 종잇조각으로 만들 수 있는 모든 길이의 순열을 숫자로 바꿔 집합에 모아 중복을 없앤 뒤, 하나씩 소수인지 나눠 본다.
        // 시간 복잡도: O(n · n! + m · √M) (n = 종잇조각 수, m = 만든 서로 다른 수의 개수, M = 그중 가장 큰 수)
        HashSet<Integer> set = new HashSet<>();
        boolean[] checked = new boolean[numbers.length()];
        check(0, "", numbers.toCharArray(), set, checked);

        int ans = 0;
        for (int n : set) {
            if (isPrime(n)) {
                ans++;
            }
        }
        return ans;
    }

    public void check(int depth, String number, char[] numbers, HashSet set,
            boolean[] checked) {
        if (depth == numbers.length) {
            return;
        }

        for (int nxt = 0; nxt < numbers.length; nxt++) {
            if (!checked[nxt]) {
                checked[nxt] = true;
                int intNumber = Integer.parseInt(number + numbers[nxt]);
                set.add(intNumber);
                check(depth + 1, number + numbers[nxt], numbers, set, checked);
                checked[nxt] = false;
            }
        }
    }

    public boolean isPrime(int n) {
        if (n < 2) {
            return false;
        }
        for (int d = 2; d * d <= n; d++) {
            if (n % d == 0) {
                return false;
            }
        }
        return true;
    }
}
