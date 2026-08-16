import os
import ast
import subprocess
import hashlib

password = os.environ.get('APP_PASSWORD', '')

username = input("Username: ")

query = "SELECT * FROM users WHERE username='" + username + "'"

os.system(username)

subprocess.call(username, shell=True)

ast.literal_eval(input("Enter expression: "))

hash = hashlib.md5(b"password").hexdigest()

print(query)
print(hash)