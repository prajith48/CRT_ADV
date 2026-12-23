def subsets(self, nums):
    r = []

    def no_of_subsets(l, t, r):
        if not l:
            r.append(t[:])
            return

        x = l[0]
        l = l[1:]

        t.append(x)
        no_of_subsets(l, t, r)

        t.pop()
        no_of_subsets(l, t, r)

    no_of_subsets(nums, [], r)
    return r
