import pandas as pd
from pprint import pprint
def extract_data(data_path):
    data = pd.read_csv(data_path, sep = '\t', header=None)
    data[["sentences", "tokens"]] = data[0].str.rsplit('.', n=1, expand=True)
    data = data.groupby("sentences")
    sentences = data[1].apply(lambda x: ' '.join(x))

    sentences_dict = {}
    for index, row in sentences.items():
        sentences_dict[index] = row

    return sentences_dict