
class Solution:
    def minMutation(self, startGene: str, endGene: str, bank: List[str]) -> int:

        if startGene == endGene:
            return 0

        bank = set(bank)

        if endGene not in bank:
            return -1

        queue = [(startGene, 0)]
        visited = {startGene}

        genes = ['A', 'C', 'G', 'T']

        while queue:
            current, steps = queue.pop(0)

            for i in range(8):
                for gene in genes:

                    new_gene = current[:i] + gene + current[i+1:]

                    if new_gene == endGene:
                        return steps + 1

                    if new_gene in bank and new_gene not in visited:
                        visited.add(new_gene)
                        queue.append((new_gene, steps + 1))

        return -1
