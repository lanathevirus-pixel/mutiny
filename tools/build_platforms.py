"""Génère les versions plateforme (itch.io, CrazyGames) à partir de mutiny/public/index.html.
Usage : python3 tools/build_platforms.py https://mutiny-jup3.onrender.com itch|crazygames
Le dossier platforms/<plateforme> est à zipper et envoyer sur la plateforme."""
import os, shutil, sys
import pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
SRC=str(ROOT/'mutiny'/'public'); SERVER=sys.argv[1] if len(sys.argv)>1 else 'https://mutiny-jup3.onrender.com'
PLAT=sys.argv[2] if len(sys.argv)>2 else 'crazygames'
OUT=str(ROOT/'platforms'/PLAT)
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT)
s=open(SRC+'/index.html').read()
og={'%OG_TITLE%':'MUTINY — The swarm awakens','%OG_DESC%':'Online social deduction game: at night, androids awaken and free their kind; by day, the swarm tries to unmask them.','%OG_IMAGE%':SERVER+'/og-en.jpg','%OG_URL%':SERVER+'/','%OG_LOCALE%':'en_US'}
for k,v in og.items(): s=s.replace(k,v)
s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta name="mutiny-server" content="'+SERVER+'">\n<meta name="mutiny-platform" content="'+PLAT+'">'+('\n<script src="https://sdk.crazygames.com/crazygames-sdk-v3.js"></script>' if PLAT=='crazygames' else ''),1)
assert '<script src="/socket.io/socket.io.js"></script>' in s
s=s.replace('<script src="/socket.io/socket.io.js"></script>','<script src="socket.io.min.js"></script>')
s=s.replace('href="/favicon.svg"','href="favicon.svg"')
s=s.replace('<html lang="fr">','<html lang="en">')
open(OUT+'/index.html','w').write(s)
shutil.copy(str(ROOT/'tools'/'socket.io.min.js'),OUT)   # client socket.io embarqué
shutil.copy(SRC+'/favicon.svg',OUT)
print(os.listdir(OUT))
