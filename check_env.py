import os
from dotenv import load_dotenv

print('cwd=', os.getcwd())
print('.env exists?', os.path.exists('.env'))

loaded = load_dotenv('.env')
print('load_dotenv returned', loaded)

v = os.getenv('OPENAI_API_KEY')
print('OPENAI_API_KEY present in os.environ?', bool(v))
if v:
    print('OPENAI_API_KEY length=', len(v))
    # Print a safe repr of the start/end to spot quoting or whitespace
    print('OPENAI_API_KEY repr start/end:', repr(v[:10]), '...', repr(v[-10:]))
else:
    print('OPENAI_API_KEY is missing or empty')

# Also show the raw .env first line for inspection (masked)
try:
    with open('.env', 'r', encoding='utf-8') as f:
        first = f.readline().rstrip('\n')
        print('.env first line repr:', repr(first[:200]))
except Exception as e:
    print('Could not read .env:', e)
