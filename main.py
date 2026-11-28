#!/usr/bin/env python3
"""Build reproducible practice papers from a local multiple-choice question bank."""
import argparse,json,random,sys
from pathlib import Path

def load_bank(path):
 p=Path(path)
 if not p.exists(): return []
 data=json.loads(p.read_text(encoding="utf-8"))
 if not isinstance(data,list): raise ValueError("question bank must be a JSON array")
 return data

def save_bank(path,items): Path(path).write_text(json.dumps(items,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def add_question(path,question,options,answer):
 items=load_bank(path); opts=[x.strip() for x in options.split("|") if x.strip()]
 if len(opts)<2: raise ValueError("provide at least two options separated by |")
 if answer<1 or answer>len(opts): raise ValueError("answer must be a 1-based option number")
 if any(x["question"].casefold()==question.casefold() for x in items): raise ValueError("duplicate question")
 items.append({"question":question.strip(),"options":opts,"answer":answer-1}); save_bank(path,items); return len(items)

def build_paper(items,count,seed):
 if not items: raise ValueError("question bank is empty")
 if count<1: raise ValueError("count must be positive")
 rng=random.Random(seed); chosen=rng.sample(items,min(count,len(items))); paper=["# Practice Paper","",f"Seed: {seed}",""]; key=["# Answer Key",""]
 for i,item in enumerate(chosen,1):
  opts=item.get("options",[]); ans=item.get("answer",-1)
  if len(opts)<2 or not 0<=ans<len(opts): raise ValueError("invalid question in bank")
  order=list(range(len(opts))); rng.shuffle(order); paper += [f"## {i}. {item['question']}",""]
  for letter,index in enumerate(order): paper.append(f"{chr(65+letter)}. {opts[index]}")
  paper.append(""); key.append(f"{i}. {chr(65+order.index(ans))}")
 return "\n".join(paper),"\n".join(key)+"\n"

def self_test():
 import tempfile
 with tempfile.TemporaryDirectory() as d:
  p=Path(d)/"bank.json"; add_question(p,"2+2?","3|4|5",2); add_question(p,"Capital of France?","Rome|Paris",2)
  paper,key=build_paper(load_bank(p),2,7); assert "Practice Paper" in paper and "Answer Key" in key and len(key.splitlines())==4
  try: add_question(p,"Bad?","Only one",1)
  except ValueError: pass
  else: raise AssertionError("invalid options accepted")
 print("QuizPress self-test: OK")

def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--self-test",action="store_true"); s=p.add_subparsers(dest="cmd")
 a=s.add_parser("add"); a.add_argument("question"); a.add_argument("--options",required=True,help="separate choices with |"); a.add_argument("--answer",type=int,required=True); a.add_argument("--bank",default="questions.json")
 b=s.add_parser("build"); b.add_argument("--bank",default="questions.json"); b.add_argument("--count",type=int,default=20); b.add_argument("--seed",type=int,default=1); b.add_argument("--output",type=Path,default=Path("paper.md"))
 x=p.parse_args()
 if x.self_test: self_test(); return 0
 if not x.cmd: p.print_help(); return 2
 try:
  if x.cmd=="add": print("question count:",add_question(x.bank,x.question,x.options,x.answer))
  else:
   paper,key=build_paper(load_bank(x.bank),x.count,x.seed); x.output.write_text(paper+"\n---\n\n"+key,encoding="utf-8"); print(x.output)
  return 0
 except (OSError,ValueError,json.JSONDecodeError) as exc: print(f"error: {exc}",file=sys.stderr); return 1
if __name__=="__main__": raise SystemExit(main())
