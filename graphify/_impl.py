import sys, ast, json, pathlib
def build(root):
    root=pathlib.Path(root); nodes=[]; edges=[]
    for f in list(root.rglob("*.py"))[:200]:
        try: tree=ast.parse(f.read_text(errors="ignore"))
        except Exception: continue
        for n in ast.walk(tree):
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)):
                nodes.append({"id":f"{f.name}:{n.name}","type":type(n).__name__})
        for n in ast.walk(tree):
            if isinstance(n,ast.Import):
                for al in n.names: edges.append({"from":str(f),"to":al.name})
    return {"nodes":nodes[:500],"edges":edges[:500]}
def main():
    a=sys.argv[1:]; root=a[a.index("--out")-1] if False else (a[0] if a else ".")
    print(json.dumps(build(root), ensure_ascii=False)[:2000])
if __name__=="__main__": main()
