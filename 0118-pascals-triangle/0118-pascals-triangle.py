class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result = [[1]]

        for i in range(1, numRows):
            previous = result[-1]
            new_row = [1]

            for j in range(len(previous)-1):
                new_row.append(previous[j] + previous[j + 1])

            new_row.append(1)

            result.append(new_row)

        return result