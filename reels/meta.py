import json,subprocess,os,sys,re
M={
'myth02':("The half of Icarus everyone forgets",44.9,"Icarus was warned about TWO things. Everyone forgets the second. 🪶\n\nToo high, the sun melts the wax. Too low, the sea takes you.","#mythology #greekmythology #icarus"),
'myth03':("Pandora never had a box",27.2,"Pandora never had a box. It was a jar. 🏺\n\nOne wrong word in a translation, and we've been saying it ever since.","#mythology #greekmythology #pandora"),
'myth04':("Achilles' heel isn't in the Iliad",1.2,"The Achilles heel isn't in Homer's Iliad. 🛡️\n\nIn that story he gets hurt, he bleeds, and he fights anyway.","#mythology #greekmythology #achilles"),
'myth05':("King Midas had donkey's ears",47.5,"Everyone knows about the gold. Almost nobody knows about the ears. 🤫\n\nNever tell a secret to a hole in the ground.","#mythology #greekmythology #kingmidas"),
'myth06':("The man who cheated death twice",16.6,"Sisyphus locked Death in chains, so nobody on earth could die. ⛓️\n\nThen he cheated him again. That's why he got the boulder.","#mythology #greekmythology #sisyphus"),
'myth07':("Why winter happens, in a few seeds",31.6,"The Greeks blamed winter on a pomegranate. ❄️\n\nIf you eat in the underworld, you have to come back.","#mythology #greekmythology #persephone"),
'myth08':("He looked back too soon",36.9,"He was a few steps from bringing her home. Then he looked back. 🎶\n\nWould you have looked?","#mythology #greekmythology #orpheus"),
'myth09':("The Minotaur had a name",22.8,"The Minotaur had a real name, and it meant the starry one. ✨\n\nHardly anyone remembers it.","#mythology #greekmythology #minotaur"),
'myth10':("Loki is the mother of a horse",48.6,"Loki isn't only the father of monsters. He's also somebody's mum. 🐴\n\nAnd the baby had eight legs.","#mythology #norsemythology #loki"),
'hist02':("The dead pope who was put on trial",17.2,"In 897, a pope was put on trial. He'd been dead for months. ⚖️\n\nThey still made someone answer for him.","#history #strangehistory #medieval"),
'hist03':("The pig that was tried for murder",2.6,"In 1457, a pig was put on trial for murder. In a real court. 🐷\n\nHer six piglets were let off. Not enough evidence.","#history #strangehistory #medieval"),
'hist04':("Thrown from a window, started a war",2.4,"Three men were thrown 70 feet from a castle window. All three lived. 🪟\n\nAngels, or a pile of dung? It depends who you ask.","#history #strangehistory #prague"),
'hist05':("The war over a bucket",24.9+1,"Two Italian cities. One stolen bucket. 🪣\n\nIt probably didn't start the war, but Modena still has it.","#history #strangehistory #italy"),
'hist06':("Australia lost a war to emus",5.3,"In 1932, Australia sent machine guns to fight some birds. The birds won. 🐦\n\nNo soldiers were hurt. Their pride was.","#history #strangehistory #emuwar"),
'hist07':("Metal nose, psychic jester, drunk elk",28.8,"A metal nose, a jester under the table, and an elk that liked beer. 🍺\n\nHe was also one of the greatest astronomers ever.","#history #strangehistory #astronomy"),
'hist08':("The worst meeting in history",20.6,"A king called an important meeting. The floor had other ideas. 🚽\n\nThis really happened in Erfurt in 1184.","#history #strangehistory #medieval"),
'hist09':("The 11 days that never happened",9.6,"Britain went to bed on 2 September and woke up on the 14th. 📅\n\nIt's still why the UK tax year ends on 5 April.","#history #strangehistory #ukhistory"),
'hist10':("The great London beer flood",3.0,"In 1814, a wave of beer swept through London. 🌊\n\nEight people died, and the brewery never had to pay their families a penny.","#history #strangehistory #londonhistory"),
}
def rec(k):
    t,c,cap,tag=M[k];m=k[0]=='m'
    cap+="\n\nFollow for a new "+("myth" if m else "strange true story")+" every day.\n\n"+tag+(" #myths" if m else "")+" #storytime"
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/home/claude/reels/{k}/out.mp4']))
    return t,c,cap,round(d)
def copy(k):
    t,c,cap,d=rec(k);subprocess.run(['bash','/home/claude/in-this-town/reels/library_copy.sh',f'/home/claude/reels/{k}/out.mp4',f'/home/claude/lib/v/{k}.mp4',str(c),f'/home/claude/lib/p/{k}.jpg'],check=True,stdin=subprocess.DEVNULL)
if __name__=='__main__':
    for k in sys.argv[1:]:copy(k);print(k,os.path.getsize(f'/home/claude/lib/v/{k}.mp4')//1000,'kB')
