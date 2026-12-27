import json,subprocess,sys,os
V=os.environ['EDU_VIDEO']
sc=json.load(open(f'edu/build/{V}/scenes.json')); S=sys.argv[1]; want=sys.argv[2].split(',')
rows=[]
for s in sc:
    if s['scene_id'] not in want: continue
    ts=[]
    for a,b in zip(s['lines'],s['lines'][1:]+[{'at':s['duration_sec']}]): ts.append(max(a['at'],b['at']-.12))
    ts=(ts+[ts[-1]]*7)[:7]; ins=[];
    for t in ts: ins+=['-ss',f'{t:.2f}','-i',f"edu/build/{V}/scenes/{s['scene_id']}.mp4"]
    o=f"{S}/r_{V}_{s['scene_id']}.png"
    subprocess.run(['ffmpeg','-loglevel','error','-y',*ins,'-filter_complex',''.join(f'[{i}]trim=end_frame=1,scale=480:270[a{i}];' for i in range(7))+''.join(f'[a{i}]' for i in range(7))+'hstack=7','-frames:v','1',o],check=True); rows.append(o)
subprocess.run(['ffmpeg','-loglevel','error','-y',*sum([['-i',r] for r in rows],[]),'-filter_complex',f'vstack={len(rows)}','-frames:v','1',f'{S}/{sys.argv[3]}'],check=True)
