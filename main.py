#import libraries
import json
import re

STOP = {'и','в','на','с','по','для','от','до','опыт','работа','знание'}

def normalize(text):
    if isinstance(text, list):
        text = {item['name']: True for item in text}
        text = " ".join(text.keys())
    text.strip().lower()
    re.sub(r'[^\w\s]',' ', text)
    words = text.split()
    return [w for w in words if len(w) > 2 and w not in STOP]
    

    
with open("candidates/cv_01.txt", "r", encoding="utf-8") as f:
    cv_text = f.read()

with open("vacancies/vacancy_01.json","r", encoding="utf-8") as f:
    vacancy = json.load(f)

skills = vacancy.get("skills", [])

cv_words = set(normalize(cv_text))
vac_words = set(normalize(skills))

common = cv_words & vac_words

print(len(common)/len(vac_words))


