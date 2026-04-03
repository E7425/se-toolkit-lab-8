import re

with open('REPORT.md', 'r') as f:
    content = f.read()

with open('REPORT_2B.md', 'r') as f:
    new_2b = f.read()

# Replace everything between '## Task 2B' and the next '## Task'
pattern = r'## Task 2B — Web client.*?(?=## Task 3A)'
content = re.sub(pattern, new_2b + '\n\n', content, flags=re.DOTALL)

with open('REPORT.md', 'w') as f:
    f.write(content)

print('REPORT.md updated')
