import os
import ast
import shlex
import subprocess
import hashlib

password = os.environ.get('PASSWORD', '')

username = input("Username: ")

query = os.environ.get('QUERY', '')  # parameterize: pass username as query argument

os.system(username)

subprocess.call(shlex.split(username), shell=False)

ast.literal_eval(input("Enter expression: "))

hash = hashlib.sha256(b"password").hexdigest()

print(query)
print(hash)