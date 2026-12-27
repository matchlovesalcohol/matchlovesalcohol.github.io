# 술 기록 페이지(아티팩트) 소스로 GitHub Pages용 읽기 전용 사본을 만든다.
# 쓰는 법: python3 tools/build.py <아티팩트 index.html> index.html
# 데이터: data/bottles.json(누구랑 제외), data/notes.json, 사진: p/<사진 id>.jpg (긴 변 1400px)
import re,sys,json
src=open(sys.argv[1],encoding='utf-8').read()
s=re.sub(r'<!--\n인수인계 메모.*?-->\n','<!-- 공개용 읽기 전용 사본. 원본은 Claude 아티팩트에서 기록하고, 이 파일은 build.py로 만든다. -->\n',src,count=1,flags=re.S)
def rep(a,b):
  global s
  assert s.count(a)==1,a[:60];s=s.replace(a,b)
rep("url=id=>'/_blob/'+encodeURIComponent(id)","url=id=>'p/'+encodeURIComponent(id)+'.jpg'")
rep("const BASE='https://claude.ai/artifact/2bNPCFNawSYNvBqpWgwR6a';","const BASE='https://matchlovesalcohol.github.io/';")
shim='''<script>
window.claude={use:async n=>n!=='db'?null:{collection:c=>({onSnapshot:(f,err)=>{fetch('data/'+c+'.json',{cache:'no-cache'}).then(r=>r.ok?r.json():[]).then(L=>f({docs:L.map(x=>({id:x.id,data:()=>x})),metadata:{}})).catch(()=>err&&err())}}),doc:()=>({set:async()=>{throw 0},update:async()=>{throw 0},delete:async()=>{throw 0}})}};
</script>
'''
rep('<script>{\nconst $=',shim+'<script>{\nconst $=')
open(sys.argv[2],'w',encoding='utf-8').write(s)
print('ok')
