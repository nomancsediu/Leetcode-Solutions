class Solution:
    def decodeString(self, s: str) -> str:
        stack = []  # each element is (prev_string, repeat_count)
        cur_num = 0
        cur_str = []
        for ch in s:
            if ch.isdigit():
                cur_num = cur_num * 10 + int(ch)  # handle multi‑digit numbers
            elif ch == '[':
                # push current context and reset for inner substring
                stack.append((''.join(cur_str), cur_num))
                cur_str = []
                cur_num = 0
            elif ch == ']':
                prev_str, repeat = stack.pop()
                cur_str = [prev_str + ''.join(cur_str) * repeat]
            else:  # letter
                cur_str.append(ch)
        return ''.join(cur_str)
