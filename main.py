import os
os.makedirs('/output',exist_ok=True)
with open('/output/entry.txt','w',encoding='utf-8') as f:
 f.write(r'''// CSV dedupe, one pass: header once, first occurrence kept in
// order, whole lines in a Set (O(n), one lookup per row).
import {readFileSync,writeFileSync,readdirSync,mkdirSync} from 'node:fs';
mkdirSync('/output',{recursive:true});
for(const name of readdirSync('/input')){
 if(!name.endsWith('.in'))continue;
 const text=readFileSync('/input/'+name,'utf8');
 const seen=new Set(),out=[];
 let pos=0,header=true,held=null;
 const emit=row=>{
  if(header){out.push(row);header=false;return;}
  const s=seen.size;seen.add(row);if(seen.size!==s)out.push(row);
 };
 while(pos<text.length){
  const nl=text.indexOf('\n',pos),end=nl<0?text.length:nl;
  let row=text.slice(pos,end);
  if(row.at(-1)==='\r')row=row.slice(0,-1); // CRLF: \r ends the line
  if(held!==null)emit(held);
  held=row; // last row waits: one trailing empty line is dropped
  pos=end+1;
 }
 if(held!==null&&(held!==''||header))emit(held);
 writeFileSync('/output/'+name.slice(0,-3)+'.out',out.length?out.join('\n')+'\n':'');
}
''')
