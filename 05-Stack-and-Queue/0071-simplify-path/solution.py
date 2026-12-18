class Solution:
    def simplifyPath(self, path: str) -> str:
        # Split by '/' to get all components; empty strings represent extra slashes
        parts = path.split('/')
        stack = []
        for part in parts:
            if part == '' or part == '.':
                # ignore empty and current directory tokens
                continue
            if part == '..':
                # go up one level if possible
                if stack:
                    stack.pop()
            else:
                # valid directory or file name (including names like '...')
                stack.append(part)
        # Reconstruct the canonical path
        return '/' + '/'.join(stack) if stack else '/'
