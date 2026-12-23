

# this one was so bad
# source https://topaz.github.io/paste/#XQAAAQBsCwAAAAAAAAA0m0pnuFI8c9Wb3/wnnQdRNg7fZuAhdzpGl81cryu8Bk8+38hU3Ew+KOpHXeYERTH+VHFLorcuX5ytXz7/hB+6FGPZ71kR7V5bGzG/PlSuzNz1XsK/JPxtUI34xO1rVRMg8IKwRfE4yGWySvZ5AVpHypJYHkXSD42unR8Cy5/cj9WO6bdXmpCuqB1qP9NVQU4gfQlEw7sqaKwaUmure2PfEKDsU0em+yvM4wAEV0+xgFeSqYfOlh0GylR3r1T3713YIdhAxMXJyXlENjQKSh9UaT5BHu7qkZ5kYkT9MloMCBTisplysSbCPfucNGnBZXFRo2ZZkYEexJRRbktvlcLbYAMeFTIQF/dfjPMTdoNMgzFgQzoIEURt7Bs901o1+/F+3IKeJBCF8e942dLUosXKGuhY30ZU/NY7CxJQyyj+jRVXZzFTlXf6DP1sInmZG6K9xPY3Mst4KZbWeSyQEw4RqRPGNpn+lBPbTGGaVwvcegJpfXC6bhsT0WiD+p5yJvCRBDAf2gEf3UgiNraIwyfJwPNfAX6caFViHhrAnfmFq8mJUTGMErVpaqJWWDIYvVkICUeHtki+sHLCwbzeUQV1mWbvFDf1JPV+6UK/ZQMKN57O8/JiupsIgIFHR1OsZ5pHYRD2ZPiecOzYSJK37gYWwYUbaavkQ3abekM8fQVhCdBEhVwkDdBzoA2vmAxMhTVRRgDJXqKHwFEIc97UFzSIXhoyIfmVfma38Tmlr1JbTTK05JR2dP2r5XZ4xvEYvh0JQ2wfgoE+igrz9s4xNDGWgox4iqG1oJqkzicC8PXVqWKhfpsE1ElmKMH218U+xpQFeZVO4tthcSJmw5yfwVABzuZAh1HyJ6AAFc3Vld3Tz9N2rWc4eo31VvoSSk8bkjvCAE6+I+Ld8uLUv524H8OnP7I9uob8tCGxMYpVmDKWuUVLJ0C38zNAcyIxqBgkkDg08v20VeLr0I3g3hX/AGALO2qvxr3XrSzAKSKFSVLUvknsjJlvxPpTw+yqaTHkmISp7W6GJNeTh+UcoPSoNK2Bg/o1ETAGjr54I4jJ6hMs66HTEDH+QZV+pgKTSh8LA/JyNqsL91uvgUm8p6aqwOe2olLCZl/GAqgcoxp3JAu+sCnLVy5Irvj14oHX1olX3uNkGTvO1InK5kioUDsLDtugTBuAyBEV3FwJ0kXHXF4PerMKrTmlwqlmH8ZGbs4sSMoyY4pyojeJsnSouz4Jq2VsC7/zkGNAn1yHb7usOf1m/DYa9A5oO9dbYkGs0AWbhGySEvdCosRwmbBK7+C+auQw/lJ16//5RpDW



import functools as ft
import itertools as it
import collections as cl
import sys
import heapq

# sys.setrecursionlimit(100000)

IN = open("input.txt").read().strip()
# summarize(IN.strip())

def solve1(maze):
    robots = [
        (r, c) for (r, c), ch in maze.items()
            if ch == "@"
    ]
    shelters = [
        (r, c) for (r, c), ch in maze.items()
            if ch == "S"
    ]
    assert len(robots) == len(shelters)

    # for part 1, the motions of the robots is independent... so attack separately
    partans = 0
    for robot in robots:
        # print("---")
        seen = set()
        queue = [ (robot, 0) ]
        while queue:
            (r, c), distance = queue.pop()
            # print((r, c), distance)
            if (r, c) in seen:
                continue
            seen.add((r, c))

            if (r, c) in shelters:
                # Arrived at one, break
                break

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                if (r + dr, c + dc) in maze.keys():
                    queue.append( ((r + dr, c + dc), distance + 1) )
        else:
            assert False

        print(distance)
        partans += distance

    print("==>", partans)
    return partans

def solve2(maze):
    robots = tuple(
        (r, c) for (r, c), ch in maze.items()
            if ch == "@"
    )
    shelters = frozenset(
        (r, c) for (r, c), ch in maze.items()
            if ch == "S"
    )
    assert len(robots) == len(shelters)

    # distance to nearest shelter
    dist = {s: 0 for s in shelters}
    dq = cl.deque(shelters)
    while dq:
        r, c = dq.popleft()
        for dr, dc in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
            nrc = (r + dr, c + dc)
            if nrc in maze.keys() and nrc not in dist:
                dist[nrc] = dist[r, c] + 1
                dq.append(nrc)

    def scoreof(robots):
        return max(dist[r] for r in robots)

    best = {robots: 0}
    heap = [ (scoreof(robots), 0, robots) ]
    while heap:
        score, dista, robots = heapq.heappop(heap)
        if dista > best[robots]:
            continue
        if all(r in shelters for r in robots):
            print("==>", dista)
            return dista

        for dr, dc in [(-1, 0), (1, 0), (0, 1), (0, -1)]:
            robots2 = tuple(
                (r + dr, c + dc) if (r + dr, c + dc) in maze.keys() else (r, c)
                    for r, c in robots
            )
            if dista + 1 < best.get(robots2, 10**50):
                best[robots2] = dista + 1
                heapq.heappush(heap, (dista + 1 + scoreof(robots2), dista + 1, robots2))

    assert False, "reached end"

ans = 1
for maze in IN.split("\n\n"):
    # print(maze)
    maze = {
        (r, c): ch
            for r, ln in enumerate(maze.split("\n"))
            for c, ch in enumerate(ln)
            if ch != "#"
    }
    print("===")
    ans *= solve2(maze) # solve2 

print("ANS:", ans)
