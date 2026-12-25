"""Research Agent: verified business facts from Google Places / website."""
import os, json, urllib.request, urllib.parse
def research(prompt, demo=False):
    if demo or not os.getenv("GOOGLE_PLACES_API_KEY"):
        return {"name":"Maynu Clinics","category":"Skin, Hair & Aesthetics Clinic","area":"Madhapur, Hyderabad","phone":"+91 90000 11244","email":"info.maynuclinics@gmail.com","website":"maynuclinics.com","rating":"5.0 (122 reviews)","services":["Skin treatments","Hair treatments","Aesthetics"],"source":"demo data from public listing"}
    q=urllib.parse.quote(prompt); key=os.environ["GOOGLE_PLACES_API_KEY"]
    url=f"https://maps.googleapis.com/maps/api/place/textsearch/json?query={q}&key={key}"
    data=json.load(urllib.request.urlopen(url))
    r=data["results"][0]
    return {"name":r.get("name"),"address":r.get("formatted_address"),"rating":r.get("rating"),"place_id":r.get("place_id"),"source":"Google Places API"}
