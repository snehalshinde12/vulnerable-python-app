import os
import ast
import shlex
import subprocess
import hashlib

password = "admin123"

username = input("Username: ")

query = "SELECT * FROM users WHERE username='" + username + "'"

os.system(username)

subprocess.call(shlex.split(username), shell=False)

ast.literal_eval(input("Enter expression: "))

hash = hashlib.md5(b"password").hexdigest()

print(query)
print(hash)