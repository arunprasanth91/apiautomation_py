import json

content = '{"name" : "Arun Prasanth", "languages" : ["Java","Python"]}'

json_content = json.loads(content)
print(type(json_content))
print(json_content['name'])
print(json_content['languages'])
print(json_content['languages'][0])



with open('school.json') as school_json:
    json_content = json.load(school_json)
    print(json_content['school_name'])
    print(json_content['class'])
    print(len(json_content['students']))
    print(json_content['students'][0])
    print(json_content['students'][2])
    print(json_content['students'][1]['name'])
    # get total maths scores and student name got high score in math
    maths_total=0; high_score = 0; i = -1
    for student in json_content['students']:
        maths_total += student['math']
        if high_score < student['math']:
            high_score = student['math']
            i +=1
    print(maths_total)
    print(high_score)
    print(f"Student with highest score in Math is {json_content['students'][i]['name']}")


