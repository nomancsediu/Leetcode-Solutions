class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for a in asteroids:
            # Process left‑moving asteroid against stack of right‑moving ones
            while stack and a < 0 < stack[-1]:
                if stack[-1] < -a:  # stack top smaller, it explodes
                    stack.pop()
                    continue
                elif stack[-1] == -a:  # equal size, both explode
                    stack.pop()
                # In both equal or larger case, current asteroid is destroyed
                break
            else:
                # No collision or current asteroid survived
                stack.append(a)
        return stack
