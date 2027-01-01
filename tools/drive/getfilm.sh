# getfilm.sh <video id> : raw film from the private Drive into the workspace, encrypted on the way
cd /home/claude/pythonforai; J=repos/compukidsdgp-creator/pythonforai/actions
[ -f /tmp/fk/k.pem ] || { mkdir -p /tmp/fk; openssl req -x509 -newkey rsa:3072 -nodes -keyout /tmp/fk/k.pem -out /tmp/fk/c.pem -days 365 -subj /CN=workspace 2>/dev/null; }
bash /tmp/d.sh film-store.yml -f 'inputs[do]=get' -f "inputs[video]=$1" -f "inputs[cert]=$(base64 -w0 /tmp/fk/c.pem)"; bash /tmp/wt.sh film-store.yml | sed -n 1p
R=$(gh api "$J/workflows/film-store.yml/runs?per_page=1" -q '.workflow_runs[0].id'); A=$(gh api $J/runs/$R/artifacts -q '.artifacts[0].id')
gh api $J/artifacts/$A/zip > /tmp/fk/f.zip && unzip -qo /tmp/fk/f.zip -d /tmp/fk && mkdir -p studio/film/$1 && openssl smime -decrypt -binary -inform DER -in /tmp/fk/film.enc -inkey /tmp/fk/k.pem -out studio/film/$1/film.mp4 && ls -la studio/film/$1/film.mp4; gh api -X DELETE $J/artifacts/$A; rm -f /tmp/fk/f.zip /tmp/fk/film.enc
