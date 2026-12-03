#the project has hardcoded secret key that can be seen from github by everyone

secret_key = "18fd24bf6a2ad4dac04a33963db1c42f"



#This can be fixed by generating secret key file that has random secret key in it that isnt shared in github.
#This means adding .flask_secret_key to .gitignore list
#from pathlib import Path
#import secrets

#key_file = Path(__file__).resolve().parent / ".flask_secret_key"
#if not key_file.exists():
#    key_file.write_text(secrets.token_hex(32), encoding="utf-8")
#secret_key = key_file.read_text(encoding="utf-8").strip()