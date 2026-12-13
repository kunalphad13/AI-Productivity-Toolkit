name = input("Enter your name: ")
branch = input("Enter your branch: ")
skills = input("Enter your skills: ")
college = input("Enter college name: ")

prompt = f"""
Create a professional student resume.

Name: {name}
Branch: {branch}
Skills: {skills}
College: {college}

Include career objective, education and skills.
"""

print(prompt)