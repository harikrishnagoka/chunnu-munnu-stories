"""python earcheck.py <slug> <mode>: Gemini writes down what it hears in the finished mix (music and effects on), compared with the script"""
import sys, subprocess, re
import build, voice
sys.stdout.reconfigure(encoding='utf-8'); slug, mode = sys.argv[1:3]; src = sys.argv[3] if len(sys.argv) > 3 else str(build.H / 'work' / slug / f'{mode}.wav')
S = build.load(slug); want = [l[1] for sh in S['shots'] for l in sh['L'] if l[1] and (mode == 'long' or (len(l) > 2 and l[2].get('s')))]
a = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', '16000', '-b:a', '48k', '-f', 'mp3', '-'], capture_output=True).stdout
import base64
ask = 'Write down all the Telugu speech in this kids film sound track, in Telugu script, in order, words only. Then on a last line starting with NOTE: say in English if any speech is hard to hear under the music, robotic, cut off or repeated, with the time.'
for m in voice.HEAR * 2:
    try:
        r = voice.post(m, {'contents': [{'parts': [{'text': ask}, {'inlineData': {'mimeType': 'audio/mp3', 'data': base64.b64encode(a).decode()}}]}], 'generationConfig': {'temperature': 0}}, 90); t = ''.join(x.get('text', '') for x in r); break
    except Exception as e: t = ''; print(m, repr(e)[:100])
n = t.rfind('NOTE:'); print(slug, mode, 'match', round(voice.sim(' '.join(want), t[:n] if n > 0 else t), 2), '|', t[n:].strip()[:500] if n >= 0 else t[-200:])
