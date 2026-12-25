import sys, json
from agents.research import research
from agents.copywriter import write_copy
from agents.builder import build
from agents.qa import qa
prompt=" ".join(a for a in sys.argv[1:] if a!="--demo") or "Build website for Maynu Clinics, Madhapur"
demo="--demo" in sys.argv
print("[1/4] Research Agent..."); facts=research(prompt,demo); print(json.dumps(facts,indent=2))
print("[2/4] Copy Agent..."); copy=write_copy(facts)
print("[3/4] Builder Agent..."); path=build(facts,copy); print("Built:",path)
print("[4/4] QA Agent..."); print(qa(facts,path))
