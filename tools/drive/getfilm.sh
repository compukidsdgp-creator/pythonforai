# getfilm.sh <video id> : raw film from the private Drive into the workspace, encrypted on the way
cd /home/claude/pythonforai; J=repos/compukidsdgp-creator/pythonforai/actions
[ -f /tmp/fk/k.pem ] || { mkdir -p /tmp/fk; openssl req -x509 -newkey rsa:3072 -nodes -keyout /tmp/fk/k.pem -out /tmp/fk/c.pem -days 365 -subj /CN=workspace 2>/dev/null; }
bash /tmp/d.sh film-store.yml -f 'inputs[do]=get' -f "inputs[video]=$1" -f "inputs[cert]=$(base64 -w0 /tmp/fk/c.pem)"; bash /tmp/wt.sh film-store.yml | sed -n 1p
git fetch -q origin +refs/heads/tmp-film:refs/remotes/origin/tmp-film
mkdir -p studio/film/$1; for f in $(git ls-tree --name-only origin/tmp-film); do git cat-file blob origin/tmp-film:$f; done > /tmp/fk/film.enc
openssl smime -decrypt -binary -inform DER -in /tmp/fk/film.enc -inkey /tmp/fk/k.pem -out /tmp/fk/film.mp4 && mv /tmp/fk/film.mp4 studio/film/$1/film.mp4 && ls -la studio/film/$1/film.mp4
bash /tmp/d.sh film-store.yml -f 'inputs[do]=clean'; rm -f /tmp/fk/film.enc
