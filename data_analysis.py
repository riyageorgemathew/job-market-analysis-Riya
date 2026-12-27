import pandas as pd

def average_salary_by_title(df):
    df["average_salary"] = (df["salary_min"] + df["salary_max"]) / 2

    average_salary = df.groupby("title")["average_salary"].mean()

    return average_salary

def most_common_skills(df):
    skills = [
    "Python", "Java", "C++", "JavaScript", "SQL", "C#", "C",
    "R", "PHP", "Ruby", "Swift", "Kotlin", "Go", "TypeScript",
    "React", "Angular", "Vue.js", "Node.js", "Express.js",
    "HTML", "CSS", "FastAPI", "Django", "Flask", "Spring Boot",
    "MySQL", "PostgreSQL", "MongoDB", "SQLite", "Redis",
    "Machine Learning", "Deep Learning", "Artificial Intelligence",
    "Data Analysis", "Data Science", "Pandas", "NumPy",
    "TensorFlow", "PyTorch", "Power BI", "Tableau", "Excel",
    "AWS", "Azure", "Google Cloud", "Docker", "Kubernetes",
    "Jenkins", "GitHub Actions", "CI/CD", "Linux",
    "Git", "GitHub", "Jira", "Postman", "VS Code",
    "REST API", "API Development", "Agile", "Scrum",
    "Unit Testing", "Debugging", "Object-Oriented Programming",
    "Communication", "Teamwork", "Problem Solving",
    "Leadership", "Project Management","Perl", "Scala", "Dart", "Objective-C", "MATLAB", "Assembly",
    "Groovy", "Haskell", "Rust", "Elixir", "Clojure",
    "Next.js", "Nuxt.js", "Svelte", "jQuery", "Bootstrap",
    "Tailwind CSS", "Redux", "Flutter", "React Native",        "ASP.NET", ".NET", "Ruby on Rails", "Laravel",
    "Symfony", "Keras", "Scikit-learn",
    "OpenCV", "NLTK", "spaCy",
    "MariaDB", "Oracle Database", "Microsoft SQL Server",
    "Cassandra", "DynamoDB", "Elasticsearch", "Snowflake",
    "BigQuery", "Databricks", "Apache Spark", "Hadoop",
    "Apache Kafka", "ETL", "Data Warehousing",
    "Amazon S3", "EC2", "Lambda", "Terraform", "Ansible",
    "CloudFormation", "OpenShift", "Helm", "Prometheus",
    "Grafana", "Nginx", "Apache",
    "Pytest", "JUnit", "Selenium", "Cypress", "Playwright",
    "Jest", "Mocha",
    "GitLab", "Bitbucket", "Maven", "Gradle", "Webpack",
    "Vite", "Bash", "PowerShell",
    "Generative AI", "Large Language Models", "LLM",
    "Natural Language Processing", "Computer Vision",
    "Neural Networks", "Reinforcement Learning",
    "Prompt Engineering", "RAG", "Hugging Face",
    "LangChain", "LlamaIndex", "MLOps",
    "TCP/IP", "DNS", "HTTP", "HTTPS",
    "GraphQL", "OAuth", "Cybersecurity", "Penetration Testing",
    "Network Security", "Encryption", "Firewalls",
    "Wireshark","Microservices", "Distributed Systems", "System Design",
    "Data Structures", "Algorithms", "Version Control", "Functional Programming",        "Blockchain", "Smart Contracts", "Solidity",
    "Embedded Systems", "Internet of Things", "IoT",
    "Robotics", "Unity", "Unreal Engine", "Blender"
    ]

    skill_counts = {}

    for skill in skills:
        count = df["description"].str.contains(
            skill, case=False, na=False, regex=False
        ).sum()

        skill_counts[skill] = count

    return pd.Series(skill_counts).sort_values(ascending=False)

def most_common_locations(df):
    return df["location"].value_counts()

def most_listed_companies(df):
    return df["company"].value_counts()