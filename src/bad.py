import subprocess
import requests

def unsafe_eval(value):
    return eval(value)

def unsafe_shell(command):
    return subprocess.run(command, shell=True)

def unsafe_request(url):
    return requests.get(url, verify=False)
