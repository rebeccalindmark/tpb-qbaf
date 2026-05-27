import pandas as pd
import networkx as nx

# qbaf graph (translate knowledge base into graph) (x,r-,r+,t)
def qbaf_graph(k,g):
    # create all nodes (x: concepts and arguments)
    for _, node in k.iterrows():
        g.add_node(
            node['id'],
            id=node['id'],
            label=node['label'],
            type=node['type'],
            base_score=node['base_score'],
            visited=node['visited'])
    # create all paths (r-,r+: relations and t: weights)
    for _, path in k.iterrows():
        if pd.notna(path['connected_to']):
            g.add_edge(
                path['id'], path['connected_to'],
                relation=path['relation'])

# classification-function (classify all arguments below main TPB-concept)
def classifier(g, c):
    c_nodes = nx.ancestors(g, c)
    for n in c_nodes:
        g.nodes[n]['classification'] = c

# emp-function (re-calculate base-scores based on user valuation)
def emp(g,c,v):
    if v == 'Low':
        q = 0.3
    elif v == 'Medium':
        q = 0.6
    elif v == 'High':
        q = 1.0
    for n_id, n in g.nodes(data=True):
        if n.get('classification') == c:
            v0 = n.get('base_score')
            t = v0 * q
            # print('Node:', n_id)
            # print('Old base score:', v0)
            # print('New base score:', t)
            # print('')
            g.nodes[n_id]['new_base_score'] = t

# df-quad (strength function)
def dfq(g):
    bottom_up = list(nx.topological_sort(g))
    for n in bottom_up:
        v0 = g.nodes[n].get('base_score')
        s_strength = []
        a_strength = []
        for n_id, _, edge in g.in_edges(n, data=True):
            if edge.get('relation') == 'support':
                s_strength.append(g.nodes[n_id].get('strength'))
            elif edge.get('relation') == 'attack':
                a_strength.append(g.nodes[n_id].get('strength'))
        # f-function
        f = 1
        for v in s_strength:
            f *= (1 - v)
        s = 1 - f
        f = 1
        for v in a_strength:
            f *= (1 - v)
        a = 1 - f
        # c-function
        if a == s:
            c = v0
        elif a > s:
            c = v0 - (v0 * abs(s-a))
        else:
            c = v0 + ((1.0 - v0) * abs(s-a))
        g.nodes[n]['strength'] = c