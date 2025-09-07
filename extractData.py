from collections import defaultdict
import csv

flat_token_list = []
with open("Data/process_s15.tsv", "r") as english_tsv:
    tsv_reader = csv.reader(english_tsv, delimiter="\t")
    
    for row in tsv_reader:
        if not row or len(row) < 5:
            continue
        
        full_id = row[0].split('.')
        
        token_dict = {
            'doc_id': full_id[0],
            'sentence_id': full_id[1],
            'token_id': full_id[2],
            'text': row[1],
            'lemma': row[2],
            'pos': row[3],
            'sense_id': row[4]
        }
        flat_token_list.append(token_dict)
    
    english_tsv.close()
        
grouped_sentences_dict = defaultdict(list)

for token in flat_token_list:
    sentence_id = token['doc_id'] + '.' + token['sentence_id']
    
    inner_token_dict = {
        'text': token['text'],
        'lemma': token['lemma'],
        'pos': token['pos'],
        'sense_id': token['sense_id']
    }
    grouped_sentences_dict[sentence_id].append(inner_token_dict)

final_sentences_list = []
for sentence_id, tokens in grouped_sentences_dict.items():
    final_sentences_list.append({
        'id': sentence_id,
        'tokens': tokens
    })

from pprint import pprint
pprint(final_sentences_list[:2])