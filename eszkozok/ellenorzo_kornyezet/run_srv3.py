import os,sys
os.environ.setdefault("DATABASE_URL","sqlite:////tmp/claude-0/run/t2.db")
os.environ.setdefault("SECRET_KEY","x"); os.environ.setdefault("OPENAI_API_KEY","sk-x")
os.environ.setdefault("PROBA_OLDAL","1"); os.environ["ADMIN_EMAILEK"]="audit1795217728@pelda.hu,teszt@pelda.hu"
sys.path.insert(0,"/tmp/claude-0/run"); os.chdir("/tmp/claude-0/run")
from app import app
app.run(port=5056)
