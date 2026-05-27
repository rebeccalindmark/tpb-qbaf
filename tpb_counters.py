# count TPB-classified arguments
def counter(g):
    at_count = 0
    sn_count = 0
    pbc_count = 0
    for _, n in g.nodes(data=True):
        classified = n.get('classification')
        if classified == 'AT':
            at_count += 1
        elif classified == 'SN':
            sn_count += 1
        elif classified == 'PBC':
            pbc_count += 1
    print('Arguments/claims classified as AT:', at_count)
    print('Arguments/claims classified as SN:', sn_count)
    print('Arguments/claims classified as PBC:', pbc_count)