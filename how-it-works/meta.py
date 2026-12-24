# title, cover seconds, caption. python3 meta.py add ID blob_url LIVE_library.json OUT_library.json | python3 meta.py status ID
import json,sys,subprocess
F="\n\nFollow Squint for a new \"how does that work?\" every day.\n\n#howitworks "
M={
'how02':("The tiny hole in your plane window",2.2,"There's a tiny hole in your plane window, and it's meant to be there. ✈️\n\nIt has two jobs, and one of them stops your view fogging up."+F+"#planes #travel #science #explained"),
'how03':("How a petrol pump knows you're full",14.2,"No camera. No computer in the nozzle. So how does a petrol pump know when to stop? ⛽\n\nThe answer is a tiny second hole at the tip."+F+"#cars #petrol #engineering #explained"),
'how04':("What happens if your lift cable snaps",2.9,"If the cable on your lift snapped, would you fall? 🛗\n\nAlmost certainly not. A man in 1854 bet his life on it."+F+"#lift #elevator #engineering #explained"),
'how05':("How your kettle knows when to stop",2.1,"Your kettle isn't checking the water. It's waiting for something else. ☕\n\nThere's a secret tunnel, usually inside the handle."+F+"#kettle #tea #science #explained"),
'how06':("How one little slider closes a zip",64.6,"Try closing a zip with just your fingers. You can't. 🤐\n\nSo how does one little slider do it?"+F+"#zip #zipper #design #explained"),
'how07':("Your bank card has no battery",1.9,"Your bank card has no battery. So what's powering it? 💳\n\nThe machine it's paying."+F+"#contactless #tech #science #explained"),
'how08':("The five guards inside your front door",2.6,"Five tiny pins are guarding your front door, and they only let one key past. 🔑\n\nPeople were using the same idea thousands of years ago."+F+"#keys #locks #engineering #explained"),
'how09':("Your fridge doesn't make cold",9.0,"Your fridge doesn't make cold. Nothing does. 🧊\n\nIt's really a heat thief."+F+"#fridge #kitchen #science #explained"),
'how10':("Why there's always water in your toilet",4.2,"There's always water sitting in your toilet, and it's doing a very important job. 🚽\n\nWithout it, your bathroom would smell of sewer."+F+"#toilet #home #inventions #explained"),
'how11':("How traffic lights know you're there",2.2,"Lots of traffic lights know when you're waiting. But they can't feel your weight. 🚦\n\nLook down at the road next time."+F+"#trafficlights #driving #science #explained"),
}
if __name__=='__main__':
    c,k=sys.argv[1:3];t,cs,cap=M[k];sec=round(json.load(open(f'/home/claude/how/{k}/lines.json'))['len'])
    if c=='add':
        url,live,out=sys.argv[3:6];D=json.load(open(live));assert all(e['id']!=k for e in D),'already there'
        D.append(dict(id=k,account='how',n=int(k[3:]),title=t,seconds=sec,status='needs-yes',post_at=None,caption=cap,video=url,poster=f'p/{k}.jpg',rev=1));open(out,'w').write(json.dumps(D,ensure_ascii=False,indent=1))
    if c=='status':
        p='/home/claude/in-this-town/how-it-works/status.json';d=json.load(open(p))
        if all(e['id']!=k for e in d['reels']):d['reels'].append(dict(id=k,title=t,file=f'how/{k}.mp4',rev=1,cover_ms=int(cs*1000),caption=cap,posted=None));json.dump(d,open(p,'w'),ensure_ascii=False,indent=1)
    if c=='cover':print(cs)
