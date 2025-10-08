from matplotlib.collections import PatchCollection
import networkx as nx
import matplotlib.pyplot as plt
import xlwings as xw


def find_largest_weight_cycle_optimized(G):
    """
    高效查找有向图中权重最大的环。

    参数：
    G (nx.DiGraph): 有向图

    返回：
    tuple: 最大权重和对应环节点列表 (weight, cycle)
    """
    # 检查图是否为有向图
    if not isinstance(G, nx.DiGraph):
        raise TypeError("G 必须是有向图 (nx.DiGraph)")

    # 初始化最大权重和对应环
    max_weight = float('-inf')
    best_cycle = []

    # 动态规划记录从某节点到达其他节点的最大权重和路径
    dp = {}
    for node in G.nodes:
        dp[node] = {}

    # 遍历每条边作为起点，进行深度优先搜索
    def dfs(node, start, visited, weight, path):
        nonlocal max_weight, best_cycle

        # 如果回到起点，形成环
        if node == start and len(path) > 1:
            if weight > max_weight:
                max_weight = weight
                best_cycle = path[:]
            return

        # 遍历邻居
        for neighbor in G.neighbors(node):
            if neighbor in visited and neighbor != start:
                continue  # 防止无关节点干扰

            # 更新权重
            edge_weight = G[node][neighbor].get('weight', 1)
            new_weight = weight + edge_weight

            # 动态规划剪枝
            if neighbor in dp[node] and dp[node][neighbor] >= new_weight:
                continue
            dp[node][neighbor] = new_weight

            # 递归继续搜索
            visited.add(neighbor)
            path.append(neighbor)
            dfs(neighbor, start, visited, new_weight, path)
            visited.remove(neighbor)
            path.pop()

    # 对每个节点启动搜索
    for start_node in G.nodes:
        dfs(start_node, start_node, set([start_node]), 0, [start_node])

    return max_weight, best_cycle
# 创建一个有向图
G = nx.DiGraph()

# 读取excel文件
wb = xw.Book('mbti.xlsx')
sht = wb.sheets['Sheet1']
for i in range(2,18):
    for j in range(2,18):
        cell = sht.range((i,j)).value
        if cell!=0:
            G.add_weighted_edges_from([(sht.range((i,1)).value,sht.range((1,j)).value,cell)])

#接近中心性
closeness_cen=nx.closeness_centrality(G, distance='1/weight')
for i in range(2,18):
    if closeness_cen.__contains__(sht.range((1, i)).value):
        sht.range((i,18)).value = closeness_cen[sht.range((1,i)).value]
print(find_largest_weight_cycle_optimized(G))
# 绘制网络图,显示节点权重
cmap=plt.cm.jet
weight=[float(v['weight']) for (r,c,v) in G.edges(data=True)]
width=[float(v['weight'])*0.15 for (r,c,v) in G.edges(data=True)]
plt.figure(figsize=(19.2, 10.8))
pos = nx.kamada_kawai_layout(G)
nx.draw_networkx_nodes(G, pos,alpha=0.6,node_size=1800)
nx.draw_networkx_labels(G,pos,font_size=20)
edges = nx.draw_networkx_edges(G, pos,
                               edge_color=weight,
                               alpha=0.85,
                               node_size=1800,
                               arrowsize=30,
                               arrows=True,
                               edge_cmap=cmap,
                               connectionstyle='arc3, rad = 0.15',  # arc控制双向，rad调线条弧度
                               width=width   # 线条宽度
                               )
# 显示colorbar
pc = PatchCollection(edges, cmap=cmap)
pc.set_array(weight)
ax = plt.gca()
ax.set_axis_off()
plt.colorbar(pc, ax=ax)
plt.savefig('mbtigragh.png', dpi=300)
#plt.show()