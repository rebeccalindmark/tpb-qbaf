from personalization import *
from key_properties import *
from tpb_counters import *

def main():
    # import TPB-data and create directed graph
    knowledge_base = pd.read_csv(filepath_or_buffer='tpb_knowledge_base.csv', sep=';')
    graph = nx.DiGraph()
    qbaf_graph(knowledge_base, graph)

    print(' ')
    print('---CLASSIFICATION FUNCTION---')
    for concept in ('AT', 'SN', 'PBC'):
        classifier(graph, concept)
    counter(graph)

    print(' ')
    print('---EMP-FUNCTIONS---')
    emp(graph, 'AT', 'Low')
    emp(graph, 'SN', 'High')
    emp(graph, 'PBC', 'High')
    print('All arguments base-scores re-calculated')

    print(' ')
    print('---DF-QUAD-FUNCTION---')
    dfq(graph)
    for concept in ('AT', 'SN', 'PBC', 'BI', 'B'):
        print('Claim:', concept, ', Strength:', graph.nodes[concept]['strength'])

    print(' ')
    print('---INITIAL-EXPLORATION-PROCESS---')
    for concept in ('AT', 'PBC', 'SN'):
        m = maximum_supporter(graph, concept)
        print(concept, ':', m.get('label'))
        # print('Base score:', w.get('base_score'))
        # print('Visited:', w.get('visited'))
        # print(' ')

    print(' ')
    print('---GOAL-CLAIM---')
    print('Goal:', goal(graph))
    m = maximum_supporter(graph, goal(graph))
    print('Next argument:', m.get('label'))

if __name__ == "__main__":
    main()