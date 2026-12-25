import subprocess

result = subprocess.run(["ipconfig"], capture_output=True, text=True, shell=True)
print(result.stdout)