#import libraries
import json
import re
import os

candidates_path = "candidates"
vacancies_path = "vacancies"

candidates_count = len(os.listdir(candidates_path))
vacancies_count = len(os.listdir(vacancies_path))

STOP = {'и','в','на','с','по','для','от','до','опыт','работа','знание'}

def extract_all_text(obj):
    texts = []
    if isinstance(obj, dict):
        for value in obj.values():
            texts.extend(extract_all_text(value))
    elif isinstance(obj, list):
        for item in obj:
            texts.extend(extract_all_text(item))
    elif isinstance(obj, str):
        texts.append(obj)
    return texts

#Нормализация (1 шаг)
def normalize(text):
    if isinstance(text, list):
        names = []
        for item in text:
            if isinstance(item, dict):
                names.append(str(item.get('name', '')))
            else:
                names.append(str(item))
        text = " ".join(names)
    elif not isinstance(text, str):
        text = str(text)

    text = text.strip().lower()          # исправлено: присваиваем результат
    text = re.sub(r'[^\w\s]', ' ', text) # исправлено: присваиваем результат
    words = text.split()
    return [w for w in words if len(w) > 2 and w not in STOP]

#Склярное произведение
def dot(a,b):
    return sum(a[i] * b[i] for i in range(len(a)))

#Нормировка от 0 до 1
def score(cv_vec, vac_vec):
    numerator = dot(cv_vec, vac_vec)
    print(f"нумератор: {numerator}")
    denominator = dot(vac_vec, vac_vec)
    print(f"денумератор: {denominator}")
    if denominator == 0:
        return 0.0 
    return min(numerator / denominator, 1.0)


for cand_name in os.listdir(candidates_path):
    candidate_path = os.path.join(candidates_path, cand_name)
    for vac_name in os.listdir(vacancies_path):
        vacancy_path = os.path.join(vacancies_path, vac_name)
        with open(candidate_path, "r", encoding="utf-8") as f:
            cv_text = f.read()

        with open(vacancy_path,"r", encoding="utf-8") as f:
            vacancy = json.load(f)

        skills = ""
        for key, value in vacancy.items():
            if "skill" in key.lower():   # сработает для skills, key_skills, user_skills и т.п.
                skills = value
                break
        
        cv_words = set(normalize(cv_text))
        vac_words = set(normalize(skills))

        common = cv_words & vac_words

        print(f"_____________________________{candidate_path}  +  {vacancy_path}______________________________")

        print(f"{len(common)/len(vac_words)}")

        cv_dict = {}
        vac_dict = {}

        for i in common:
            cv_dict[i] = normalize(cv_text).count(i)
            vac_dict[i] = normalize(skills).count(i)

        cv_vec = list(cv_dict.values())
        vac_vec = list(vac_dict.values())

        print(dot(cv_vec,vac_vec))
        print(dot(vac_vec,vac_vec))
        print(score(cv_vec,vac_vec))
        print(f"_____________________________________________________________________________________________________________")

