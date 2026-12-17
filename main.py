import os
from pathlib import Path

ENTRY = """// main.mjs - dedupe CSV: header once unchanged, first row wins, order kept.
import{readFileSync,writeFileSync,readdirSync,mkdirSync}from'node:fs';
mkdirSync('/output',{recursive:true});
const arg=process.argv[2]?.split('/').at(-1).replace(/\\.in$/,'');
const ids=arg?[arg]:readdirSync('/input').filter(f=>f.endsWith('.in')).map(f=>f.slice(0,-3));
for(const id of ids){
  const lines=readFileSync(`/input/${id}.in`,'utf8').split('\\n');
  if(lines.at(-1)==='')lines.pop(); // ignore a single trailing empty line
  const seen=new Set(),out=lines.slice(0,1); // header is not a data row
  for(let i=1;i<lines.length;i++)
    if(seen.size<seen.add(lines[i]).size)out.push(lines[i]); // 1 lookup/row
  writeFileSync(`/output/${id}.out`,out.length?out.join('\\n')+'\\n':'');
}
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
