class Solution:
    def toggleLightBulbs(self, bulbs):
        on = set()
        for x in bulbs:
            if x in on:
                on.remove(x)
            else:
                on.add(x)

        return sorted(on)