import java.util.Arrays;

public class Solution {
    private String s;
    private int[] first = new int[26];
    private int[] last = new int[26];

    public String solution(String sentence) {
        // 문구를 단어 구간으로 나누는 DP다. 기호는 한 단어에만 쓰이므로 구간은 안에 든 기호의 모든 등장을 품어야 하고, 구간의 첫 글자에 따라 후보가 정해진다.
        // 소문자 y로 시작하면 y의 마지막 등장까지(규칙 2), 대문자로 시작하면 대문자만 이어진 구간이거나 다음 기호 x의 마지막 등장 바로 뒤 대문자까지(규칙 1)다.
        // 시간 복잡도: O(n^3) (대문자만 이어진 구간에서는 후보 단어를 만들 때마다 substring으로 길이만큼 복사한다)
        s = sentence;
        int n = s.length();
        Arrays.fill(first, -1);
        for (int k = 0; k < n; k++) {
            char ch = s.charAt(k);
            if (Character.isLowerCase(ch)) {
                if (first[ch - 'a'] < 0) {
                    first[ch - 'a'] = k;
                }
                last[ch - 'a'] = k;
            }
        }

        // words[j]는 앞 j글자를 나눈 가장 적은 단어 수, 대문자만 이어진 부분이 쓸데없이 쪼개지지 않게 한다.
        int[] words = new int[n + 1];
        int[] prev = new int[n + 1];
        String[] word = new String[n + 1];
        Arrays.fill(words, Integer.MAX_VALUE);
        words[0] = 0;
        for (int i = 0; i < n; i++) {
            if (words[i] == Integer.MAX_VALUE) {
                continue;
            }
            char head = s.charAt(i);
            if (Character.isLowerCase(head)) {
                int j = last[head - 'a'] + 1;
                relax(words, prev, word, i, j, decodeWrapped(i, j));
                continue;
            }
            for (int j = i + 1; j <= n && Character.isUpperCase(s.charAt(j - 1)); j++) {
                relax(words, prev, word, i, j, s.substring(i, j));
            }
            if (i + 1 < n && Character.isLowerCase(s.charAt(i + 1))) {
                int j = last[s.charAt(i + 1) - 'a'] + 2;
                if (j <= n && ownsSymbols(i, j)) {
                    relax(words, prev, word, i, j, decodeSpaced(i, j));
                }
            }
        }

        if (words[n] == Integer.MAX_VALUE) {
            return "invalid";
        }
        StringBuilder answer = new StringBuilder();
        for (int j = n; j > 0; j = prev[j]) {
            answer.insert(0, word[j]).insert(0, ' ');
        }
        return answer.substring(1);
    }

    private void relax(int[] words, int[] prev, String[] word, int i, int j, String decoded) {
        if (decoded != null && words[i] + 1 < words[j]) {
            words[j] = words[i] + 1;
            prev[j] = i;
            word[j] = decoded;
        }
    }

    // 구간 밖에 등장하는 기호가 하나라도 있으면 그 기호를 다른 단어와 나눠 쓴 것이다.
    private boolean ownsSymbols(int i, int j) {
        for (int k = i; k < j; k++) {
            char ch = s.charAt(k);
            if (Character.isLowerCase(ch) && (first[ch - 'a'] < i || last[ch - 'a'] >= j)) {
                return false;
            }
        }
        return true;
    }

    // y WORD y 꼴(규칙 2)이고, 안쪽은 기호 없는 단어이거나 규칙 1이 적용된 단어다.
    private String decodeWrapped(int i, int j) {
        if (j - i < 3 || s.charAt(j - 1) != s.charAt(i) || !ownsSymbols(i, j)) {
            return null;
        }
        boolean plain = true;
        for (int k = i + 1; k < j - 1; k++) {
            char ch = s.charAt(k);
            if (ch == s.charAt(i)) {
                return null;
            }
            plain &= Character.isUpperCase(ch);
        }
        return plain ? s.substring(i + 1, j - 1) : decodeSpaced(i + 1, j - 1);
    }

    // AxBxC 꼴(규칙 1)이면 기호를 뺀 단어를, 아니면 null을 돌려준다.
    private String decodeSpaced(int i, int j) {
        if (j - i < 3 || (j - i) % 2 == 0) {
            return null;
        }
        char symbol = s.charAt(i + 1);
        StringBuilder decoded = new StringBuilder();
        for (int k = i; k < j; k++) {
            char ch = s.charAt(k);
            if ((k - i) % 2 == 0 ? !Character.isUpperCase(ch) : ch != symbol) {
                return null;
            }
            if ((k - i) % 2 == 0) {
                decoded.append(ch);
            }
        }
        return decoded.toString();
    }
}
