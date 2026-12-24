from langchain_huggingface import HuggingFaceEmbeddings
import numpy as np
model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

def get_vector(word):
  return model.embed_query(word)
def cosine_similarity(a,b):
  a,b=np.array(a),np.array(b)
  return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))

word1="cat"
word2="dog"
word3="car"

vec_1=get_vector(word1)
vec_2=get_vector(word2)
vec_3=get_vector(word3)

print(vec_1)
print(len(vec_1))

sim_bet_cat_dog= cosine_similarity(vec_1,vec_2)
sim_bet_cat_car= cosine_similarity(vec_1,vec_3)
sim_bet_car_car= cosine_similarity(vec_3,vec_3)

print(f"Similarity  cat and dog:{sim_bet_cat_dog}")
print(f"Similarity cat and car :{sim_bet_cat_car}")
print(f"Similarity car and car :{sim_bet_car_car}")
