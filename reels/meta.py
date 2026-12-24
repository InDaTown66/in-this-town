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
'myth11':("Thor in a wedding dress",26.5,"Thor lost his hammer. The plan to get it back involved a veil. 👰🔨\n\nThis one is from an old Norse poem, and it's real.","#mythology #norsemythology #thor"),
'myth12':("She told the truth and nobody believed her",1.2,"Cassandra could see the future. The curse was that nobody would ever listen. 👁️\n\nShe even warned them about the horse.","#mythology #greekmythology #cassandra"),
'myth13':("The spider who bought every story",12.9,"The price was a python, a leopard and a swarm of hornets. Anansi is a spider. 🕷️\n\nA story from the Akan people of West Africa.","#mythology #anansi #africanmythology"),
'myth14':("The monster that ate your heart",37.0,"In ancient Egypt, dying wasn't the scary part. The scales were. ⚖️\n\nSo they were buried with a spell, just in case.","#mythology #egyptianmythology #anubis"),
'myth15':("Echo and Narcissus",42.5,"He'd live a long life, as long as he never knew himself. 🌼\n\nListen to the very end.","#mythology #greekmythology #narcissus"),
'hist11':("The bear who joined the army",26.0,"He had a rank, a number and his own paybook. He was also a bear. 🐻\n\nWojtek ended up as a corporal.","#history #strangehistory #ww2"),
'hist12':("The man who sold the Eiffel Tower twice",6.5,"He didn't own it. That didn't stop him selling it. Twice. 🗼\n\nVictor Lustig, 1925.","#history #strangehistory #paris"),
'hist13':("The day it rained meat",1.6,"In 1876 it rained meat in Kentucky, and two men decided to taste it. 🥩\n\nThe best explanation makes it so much worse.","#history #strangehistory #kentucky"),
'hist14':("The Great Stink of London",6.0,"In 1858, London smelled so bad that it changed the law. 🤢\n\nAnd it saved thousands of lives by accident.","#history #strangehistory #londonhistory"),
'hist15':("The chicken that lived without a head",16.8,"Mike lost his head in 1945. Then he went on tour. 🐔\n\nTrue story, and his town still throws him a party.","#history #strangehistory #mikethechicken"),
'myth16':("Humanity was once saved by beer",13.0,"Sekhmet wouldn't stop. So Ra gave her a drink. 🍺\n\nOne of the strangest stories from ancient Egypt.","#mythology #egyptianmythology #ancientegypt"),
'myth17':("He beat up the sun for being too fast",40.0,"The days were too short, so Maui went and had a word with the sun. ☀️\n\nA story told across the Pacific.","#mythology #maui #polynesianmythology"),
'myth18':("Why spiders are called arachnids",52.5,"She beat a goddess at weaving. It did not end well. 🕷️\n\nBe nice to the one in your ceiling.","#mythology #greekmythology #arachne"),
'hist16':("The worst marathon ever run",45.0,"Rat poison, rotten apples, wild dogs and a car. 🏃\n\nThe 1904 Olympic marathon. Fourth place had a nap.","#history #strangehistory #olympics"),
'hist17':("When you could post a baby",2.0,"In 1913, people posted their children. With stamps. 📮\n\nIt was cheaper than the train.","#history #strangehistory #1910s"),
'hist18':("She was on all three ships",6.4,"The Olympic. The Titanic. The Britannic. Violet Jessop was on every one. 🚢\n\nThen she went back to work.","#history #strangehistory #titanic"),
'myth19':("Killed by a sprig of mistletoe",3.9,"Fire, iron, stones and snakes all promised not to hurt him. Nobody asked the mistletoe. 🌿\n\nThe death of Baldr, from the old Norse stories.","#mythology #norsemythology #loki"),
'hist19':("America's real-life bat bomb",3.6,"Tiny bombs. Real bats. One open door. 🦇\n\nThe idea came from a dentist, and the president said he wasn't a nut.","#history #strangehistory #ww2"),
'myth20':("The day the sun went on strike",2.6,"The sun hid in a cave, so the gods threw a party outside. ☀️\n\nA story from Japan, more than a thousand years old.","#mythology #japanesemythology #amaterasu"),
'hist20':("The luckiest fool in America",3.5,"He sold bed warmers to the Caribbean and coal to Newcastle. It worked. 🎩\n\nTimothy Dexter, who also went to his own funeral.","#history #strangehistory #timothydexter"),
'myth21':("The man who was granted forever",21.6,"She asked Zeus to let him live forever. She forgot one tiny detail. ⏳\n\nThink of Tithonus next time you hear a cicada.","#mythology #greekmythology #tithonus"),
'hist21':("The baboon who ran the railway",3.6,"Signalman wanted. Must have own tail. 🐒\n\nJack the baboon worked the railway signals in South Africa for nine years.","#history #strangehistory #railway"),
'myth22':("There used to be ten suns",2.6,"Ten suns, one archer, and a rabbit that really is on the moon. 🏹\n\nA story from China, still told every Mid-Autumn Festival.","#mythology #chinesemythology #change"),
'hist22':("The bat people on the moon",24.3,"Bison, one-horned goats and bat people. On the moon. In the newspaper. 🦇\n\nThe Great Moon Hoax of 1835.","#history #strangehistory #moonhoax"),
'myth23':("The chain made from a cat's footsteps",37.6,"The strongest chain in the world was a ribbon. It cost one god his hand. 🐺\n\nAnd you say his name every single week.","#mythology #norsemythology #fenrir"),
'hist23':("The fake of the fake",28.5,"A stone giant, a showman, and a copy of a fake. 🗿\n\nThe Cardiff Giant fooled thousands of people in 1869.","#history #strangehistory #cardiffgiant"),
'myth24':("The woman made of flowers",17.3,"Two wizards made a wife out of flowers. Nobody asked her. 🦉\n\nThis is Blodeuwedd, from the old Welsh stories.","#mythology #welshmythology #blodeuwedd"),
'hist24':("He tricked France into eating potatoes",12.0,"Want people to try something? Tell them it's guarded. 🥔\n\nParmentier, the man people still thank with potatoes.","#history #strangehistory #potato"),
'myth25':("The hero called Nobody",3.6,"One giant, one eye, and the best fake name in history. 👁️\n\nThis is Odysseus and the Cyclops, from Homer's Odyssey.","#mythology #greekmythology #odyssey"),
'hist25':("The chess machine that beat Napoleon",22.9,"A robot chess champion. In 1770. ♟️\n\nThe Mechanical Turk fooled people for more than eighty years.","#history #strangehistory #chess"),
'myth26':("The giant who dressed as a baby",4.2,"How do you win a fight with a bigger giant? Bonnet. Cradle. Beard. 👶\n\nThis is Finn McCool, from the Irish legend of the Giant's Causeway.","#mythology #irishmythology #giantscauseway"),
'hist26':("The Emperor of the United States",5.0,"He was broke. He was the Emperor. San Francisco said fine. 👑\n\nEmperor Norton the First, 1859 to 1880.","#history #strangehistory #emperornorton"),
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
