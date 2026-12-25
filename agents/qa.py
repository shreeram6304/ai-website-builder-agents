"""QA Agent: fact check build vs research."""
def qa(f,path):
    html=open(path).read(); issues=[]
    if f["name"] not in html: issues.append("Business name missing")
    if f.get("phone") and f["phone"] not in html: issues.append("Phone missing")
    return {"passed":not issues,"issues":issues}
