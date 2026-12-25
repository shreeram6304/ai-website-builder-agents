"""Copy Agent: original copy from verified facts only."""
def write_copy(f):
    return {"hero":f"{f['name']} — {f.get('category','')}", "about":f"Located in {f.get('area','')}. Rated {f.get('rating','[TO CONFIRM]')}.", "services":f.get("services",[]), "cta":"Book on WhatsApp"}
