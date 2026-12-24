import csv

def create_csv() -> None:

    with open(file='vacancy.csv', mode='w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            'link',
            'job_title',
            'salary',
            'work_experience',
            'work_format',
            'company_name',
            'key_skills',
            'address'

        ])
        

def add_csv() -> None:
    create_csv()

    for link in get_link(url=URL, headers=HEADERS):
        vacancy = get_vacancy(link=link, headers=HEADERS)
        write_csv(vacancy=vacancy)
        

def write_csv(vacancy: Vacancy) -> None:
    with open(file='vacancy.csv', mode='a', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([
            vacancy.link,
            vacancy.job_title,
            vacancy.salary,
            vacancy.work_experience,
            vacancy.work_format,
            vacancy.company_name,
            vacancy.key_skills,
            vacancy.address
        ])