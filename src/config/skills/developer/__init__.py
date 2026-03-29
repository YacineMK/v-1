from pathlib import Path
from agno.skills import Skills, LocalSkills

skills_dir = Path(__file__).parent

developer_skills = Skills(loaders=[LocalSkills(str(skills_dir))])