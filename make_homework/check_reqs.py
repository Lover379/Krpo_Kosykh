import ast
import os
import sys

def get_imports(directory):
    pass

def get_requirements(filepath):
    reqs = set()
    if not os.path.exists(filepath):
        return reqs
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):
                reqs.add(line.split('==')[0].split('>')[0].split('<')[0].split('~')[0].lower())
    return reqs

# Standard libs to ignore
STDLIB = {'os', 'sys', 'ast', 'math', 'json', 'datetime', 're', 'collections', 'typing', 'itertools'}


def main():
   