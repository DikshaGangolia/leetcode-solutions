from collections import deque
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        total_groups = m
        for i in range(n):
            if group[i] == -1:
                group[i] = total_groups
                total_groups += 1
        item_adj = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_adj = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups
        for curr in range(n):
            g_curr = group[curr]
            for prev in beforeItems[curr]:
                item_adj[prev].append(curr)
                item_indegree[curr] += 1
                g_prev = group[prev]
                if g_prev != g_curr and g_curr not in group_adj[g_prev]:
                    group_adj[g_prev].add(g_curr)
                    group_indegree[g_curr] += 1
        def topo_sort(num_nodes, adj, indegree):
            q = deque(i for i in range(num_nodes) if indegree[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == num_nodes else []
        group_order = topo_sort(total_groups, group_adj, group_indegree)
        if not group_order:
            return []
        item_order = topo_sort(n, item_adj, item_indegree)
        if not item_order:
            return []
        grouped_items = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)
        res = []
        for g in group_order:
            res.extend(grouped_items[g])
        return res