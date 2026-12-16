class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        resultat = []
        candidats = []
        debut = 0

        for droite in range(len(nums)):
            while len(candidats) > debut and nums[candidats[-1]] < nums[droite]:
                candidats.pop()

            candidats.append(droite)

            if candidats[debut] <= droite - k:
                debut += 1
            
            if droite >= k - 1:
                resultat.append(nums[candidats[debut]])
        
        return resultat