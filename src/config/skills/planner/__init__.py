from pathlib import Path
from agno.skills import Skills, LocalSkills

skills_dir = Path(__file__).parent

planner_skills = Skills(loaders=[LocalSkills(str(skills_dir))])