class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        fleets = []
        for distance, speeds in zip(position,speed):
            fleets.append([distance, speeds])

        fleets.sort(reverse = True)
        for distance, speed in fleets:
            time = (target - distance) / speed
            #assume first element in stack is part of the first fleet
            if not stack:
                stack.append(time)

            if time > stack[-1]:
                stack.append(time)


        return len(stack)