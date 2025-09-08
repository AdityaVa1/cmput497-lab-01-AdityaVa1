from utils.extractData import extract_data
from pprint import pprint
from google.cloud import translate_v2 as translate
data_path = "data/process_s15.tsv"

the_dict = extract_data(data_path)

import google.cloud.translate_v2 as translate
import json
import google.auth

# Your service account key, read from the text file
with open("gcp_key.txt", "r") as f:
    key_string = f.read()

# Load the JSON string into a dictionary
key_data = json.loads(key_string)

# Create a credentials object from the key data
credentials, project = google.auth.load_credentials_from_dict(key_data)

# Initialize the client using the credentials object
client = translate.Client(credentials=credentials)

text = "Hello, Welcome to google cloud"

result = client.translate(text, target_language="fr")

print(result["translatedText"])

result_2 = client.detect_language(result["translatedText"])

print(result_2["language"])