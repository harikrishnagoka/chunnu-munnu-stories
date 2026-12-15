# 30 s Short. (id, who, Telugu, English, pause_before) | ("hold", id, seconds). who: a Ammamma, c Chunnu, m Munnu
S = [
 ("l1", "m", "అమ్మమ్మా, సంక్రాంతికి గాలిపటాలు ఎందుకు ఎగరేస్తాం?", "Ammamma, why do we fly kites on Sankranti?", 0.25),
 ("l2", "a", "సంక్రాంతి రోజు నుంచి సూర్యుడు ఉత్తరం వైపు ప్రయాణం మొదలుపెడతాడు. దాన్నే ఉత్తరాయణం అంటారు.", "From Sankranti, the sun begins its journey north. We call it Uttarayanam.", 0.3),
 ("l3", "a", "పొలాల్లో పంట ఇంటికి వస్తుంది. అందరి ఇళ్ళల్లో సంతోషమే!", "The harvest comes home from the fields. Every home is full of joy!", 0.25),
 ("l4", "a", "చలికాలం ఉదయం ఎండ మన ఒంటికి మంచిది. అందుకే మేడ మీద ఎండలో గాలిపటాలు ఎగరేస్తాం.", "The winter morning sun is good for our bodies. So we fly kites up on the terrace, in the sun.", 0.25),
 ("l5", "a", "ఎత్తుకు ఎగిరే గాలిపటం, సూర్యుడికి మన థ్యాంక్యూ!", "A kite flying high is our thank you to the sun!", 0.25),
 ("l6", "c", "థ్యాంక్యూ సూర్యుడా! ఇంకా ఎత్తుకు!", "Thank you, Sun! Higher and higher!", 0.2),
 ("l7", "m", "అందరికీ హ్యాపీ సంక్రాంతి!", "Happy Sankranti, everyone!", 0.15),
 ("hold", "end", 1.0),
]
if __name__ == '__main__':
    import json; json.dump(S, open('voice/script.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    md = ['# సంక్రాంతికి గాలిపటాలు ఎందుకు? (Why kites on Sankranti) — 30 s Short script', '', '| id | who | Telugu | English |', '|---|---|---|---|']
    md += [f'| {s[0]} | {s[1]} | {s[2]} | {s[3]} |' for s in S if s[0] != 'hold']
    open(r'C:/Claude/Drive/Chunnu Munnu Channel/12-Stories/05-sankranti-galipatalu/script.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
