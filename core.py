import os,hashlib,stat,json,re
from pathlib import Path
def linked(p):
    s=p.lstat();return p.is_symlink() or bool(getattr(s,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0))
def scan(folder):
    if not folder or not Path(folder).is_dir() or linked(Path(folder)):raise ValueError("Select a regular folder.")
    root=Path(folder);items={};skipped=0
    def fail(e):raise e
    for base,dirs,files in os.walk(root,followlinks=False,onerror=fail):
        for d in dirs[:]:
            if linked(Path(base)/d):dirs.remove(d);skipped+=1
        for n in files:
            p=Path(base)/n
            if linked(p) or not p.is_file():skipped+=1;continue
            s=p.stat();h=hashlib.sha256()
            with p.open("rb") as stream:
                for b in iter(lambda:stream.read(1024*1024),b""):h.update(b)
            t=p.stat()
            if (s.st_size,s.st_mtime_ns)!=(t.st_size,t.st_mtime_ns):raise OSError("Changed during scan: "+str(p))
            items[p.relative_to(root).as_posix()]=h.hexdigest()
    return items,skipped
def save(folder,path):
    if not path or not folder:raise ValueError("Choose folder and snapshot file.")
    if Path(path).resolve().is_relative_to(Path(folder).resolve()):raise ValueError("Snapshot must be outside source folder.")
    files,skipped=scan(folder)
    with open(path,"x",encoding="utf-8") as f:json.dump({"version":1,"files":files,"skipped":skipped},f,ensure_ascii=False,indent=2)
    return f"Saved {len(files)} SHA-256 entries; skipped {skipped} links/special items."
def load(path):
    if not path:raise ValueError("Choose snapshot.")
    with open(path,encoding="utf-8") as f:d=json.load(f)
    if d.get("version")!=1 or not isinstance(d.get("files"),dict):raise ValueError("Unsupported snapshot.")
    for key,value in d["files"].items():
        if not isinstance(key,str) or not key or key.startswith("/") or ".." in key.split("/") or not isinstance(value,str) or not re.fullmatch("[0-9a-f]{64}",value):raise ValueError("Invalid snapshot entry.")
    return d["files"]
def differences(old,new):
    result=[];removed=set(old)-set(new);added=set(new)-set(old)
    for k in sorted(set(old)&set(new)):
        if old[k]!=new[k]:result.append(("Modified",k))
    by_old={};by_new={}
    for k in removed:by_old.setdefault(old[k],[]).append(k)
    for k in added:by_new.setdefault(new[k],[]).append(k)
    for sha,a in sorted(by_old.items()):
        b=by_new.get(sha,[])
        if len(a)==len(b)==1:
            result.append(("Likely relocated",a[0]+" -> "+b[0]));removed.remove(a[0]);added.remove(b[0])
    result.extend(("Missing",k) for k in sorted(removed));result.extend(("New",k) for k in sorted(added))
    return result
def compare(folder,path):
    old=load(path);now,skipped=scan(folder);diff=differences(old,now)
    return f"Baseline {len(old)} files; current {len(now)}; skipped {skipped}.\nChanges: {len(diff)}\n"+"\n".join(f"{a}: {b}" for a,b in diff)
