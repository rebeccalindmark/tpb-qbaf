import pandas as pd
from pyvis.network import Network
import webbrowser; import os

#import TPB-data and create directed graph
taxonomy = pd.read_csv('tpb_knowledge_base.csv', sep=';')
directed_graph = Network(directed=True)

#create all nodes (concepts and arguments)
for _, node in taxonomy.iterrows():
    directed_graph.add_node(
        node['id'],
        label=str(node['id']),
        title=node['label'],
        size=30 if node['type'] == 'claim' else 15,
        color='green' if node['type'] == 'claim' else 'blue')

#create all paths (relations and base scores)
for _, path in taxonomy.iterrows():
    if pd.notna(path['connected_to']):
        directed_graph.add_edge(
            path['id'], path['connected_to'],
            label=str(path['base_score']),
            width=path['base_score']*4 if path['relation'] == 'support' else path['base_score']*2,
            color='red' if path['relation'] == 'attack' else 'green')

#save and open in browser
directed_graph.save_graph('tpb_qbaf.html')
webbrowser.open('file://' + os.path.abspath('Vidareutveckla/tpb_qbaf.html'))