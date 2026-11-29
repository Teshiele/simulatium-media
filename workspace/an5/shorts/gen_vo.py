import requests, json, base64, sys, os, subprocess
from vo_scripts import VO
K = open('/home/claude/bbc/.key').read().strip(); H = {'xi-api-key': K}
V = 'VQsuBbuxLjnKBgYLa5sd'
for name in sys.argv[1].split(','):
    seed = int(os.environ.get('SEED', 20000))
    r = requests.post(f'https://api.elevenlabs.io/v1/text-to-speech/{V}?output_format=pcm_44100', headers=H, timeout=600,
                      json={'text': '\n'.join(VO[name]), 'model_id': 'eleven_v3', 'seed': seed,
                            'voice_settings': {'stability': 0.5, 'similarity_boost': 0.8, 'style': 0.0, 'use_speaker_boost': True}})
    assert r.status_code == 200, r.text[:300]
    open(f'vo/{name}.pcm', 'wb').write(r.content)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', '44100', '-ac', '1', '-i', f'vo/{name}.pcm', '-af',
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,aresample=48000',
                    f'vo/{name}.wav'], check=True)
    os.remove(f'vo/{name}.pcm')
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'vo/{name}.wav'], capture_output=True, text=True).stdout)
    print(name, round(d, 2), 's')
