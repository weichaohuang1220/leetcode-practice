#!/usr/bin/env python 
# -*- coding:utf-8 -*-

# Boyer moore
#When votes come to zero, current number become a new candidate.
#Every single number against each other except for itself.
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = nums[0]
        votes = 0

        for num in nums:
            if votes == 0:
                candidate = num

            if num == candidate:
                votes += 1
            else:
                votes -= 1

        return candidate

