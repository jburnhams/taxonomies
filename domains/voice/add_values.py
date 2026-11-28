import json
src=None
for line in open('/root/.claude/projects/-home-user/6bffa778-fe4c-5a12-9f6d-be7a0db82305.jsonl'):
    if 'def E(label,id_,facet' in line:
        d=json.loads(line)
        msg=d.get('message',{})
        for c in msg.get('content',[]) if isinstance(msg.get('content'),list) else []:
            if c.get('type')=='tool_use' and 'def E(label' in json.dumps(c):
                src=c['input']['command']
print(bool(src))
body=src.split("python3 - <<'EOF'\n",1)[1].rsplit("\nEOF",1)[0]
body=body.replace(r'm=re.search(r"^### .*\(`"+tid',r'm=re.search(r"^### [^\n]*\(`"+tid')
open('add_values.py','w').write(body)