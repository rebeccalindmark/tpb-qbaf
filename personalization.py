# find the maximum base score supporter of a chosen concept
def maximum_supporter(g, c):
    max_score = 0
    winner = None
    for argument,_ , edge in g.in_edges(c, data=True):
        node_data = g.nodes[argument]
        is_argument = node_data.get('type') == 'argument'
        is_supporter = edge.get('relation') == 'support'
        is_not_visited = node_data.get('visited') != True
        if is_argument and is_supporter and is_not_visited:
            score = node_data.get('base_score')
            if score > max_score:
                max_score = score
                winner = argument
    if winner:
        g.nodes[winner]['visited'] = True
        return g.nodes[winner]
    else:
        return 'All visited'

def goal(g):
    goal = None
    s = 1
    for claim in ['AT','SN','PBC']:
        strength = g.nodes[claim]['strength']
        if strength < s:
            s = strength
            goal = claim
    return goal