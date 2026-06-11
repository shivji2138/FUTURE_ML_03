skillset=['python','machine learning', 'sql', 'flask', 'api', 'git', 'data analysis', 'nlp']

def extract_skills(text):
    found_skills = []

    for skill in skillset:
        if skill.lower() in text.lower():
            found_skills.append(skill)
    
    return list(set(found_skills))