#!/usr/bin/env bash
# Oturum sonu kaydı: değişiklikleri commit'ler ve GitHub'a gönderir.
# Kullanım:  ./scripts/kaydet.sh                 (otomatik mesaj)
#            ./scripts/kaydet.sh "GCC-PHAT testi"  (kendi mesajın)
# data/, .venv ve büyük dosyalar .gitignore sayesinde gitmez.
set -e
cd "$(dirname "$0")/.."

git add -A
if git diff --cached --quiet; then
  echo "Kaydedilecek değişiklik yok."
else
  echo "Gönderilecek değişiklikler:"
  git diff --cached --stat
  git commit -q -m "${1:-Oturum sonu: $(date '+%Y-%m-%d %H:%M')}"
fi
git push -q && echo "GitHub'a gönderildi: $(git log -1 --format='%h %s')"
