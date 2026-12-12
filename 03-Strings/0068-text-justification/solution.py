class Solution:
    def fullJustify(self, words, maxWidth):
        res = []
        i = 0
        n = len(words)
        while i < n:
            # collect words for the current line
            line_len = len(words[i])
            j = i + 1
            while j < n and line_len + 1 + len(words[j]) <= maxWidth:
                line_len += 1 + len(words[j])  # 1 for the space before the word
                j += 1
            count = j - i
            # last line or single word line
            if j == n or count == 1:
                line = ' '.join(words[i:j])
                line += ' ' * (maxWidth - len(line))
            else:
                total_spaces = maxWidth - sum(len(w) for w in words[i:j])
                gaps = count - 1
                base = total_spaces // gaps
                extra = total_spaces % gaps
                line_parts = []
                for k in range(gaps):
                    line_parts.append(words[i + k])
                    spaces = base + (1 if k < extra else 0)
                    line_parts.append(' ' * spaces)
                line_parts.append(words[j - 1])
                line = ''.join(line_parts)
            res.append(line)
            i = j
        return res
