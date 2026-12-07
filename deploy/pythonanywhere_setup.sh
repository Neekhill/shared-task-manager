#!/usr/bin/env bash
# One-time (and re-runnable) setup for PythonAnywhere.
# Run from a PythonAnywhere Bash console AFTER creating the web app
# (Web tab -> Add a new web app -> Manual configuration -> Python 3.10):
#
#   bash ~/shared-task-manager/deploy/pythonanywhere_setup.sh
#
set -euo pipefail

PY=python3.10
PROJECT_DIR="$HOME/shared-task-manager"
VENV_DIR="$HOME/.virtualenvs/shared-task-manager"
DOMAIN="${USER,,}.pythonanywhere.com"
WSGI_FILE="/var/www/${DOMAIN//./_}_wsgi.py"

cd "$PROJECT_DIR"

echo "==> Virtualenv: $VENV_DIR"
[ -d "$VENV_DIR" ] || "$PY" -m venv "$VENV_DIR"
"$VENV_DIR/bin/pip" install -q --upgrade pip
"$VENV_DIR/bin/pip" install -q -r requirements.txt

if [ ! -f .env ]; then
  echo "==> Writing .env (new secret key)"
  SECRET=$("$VENV_DIR/bin/python" -c 'import secrets; print(secrets.token_urlsafe(50))')
  cat > .env <<ENV
DJANGO_SECRET_KEY=$SECRET
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=$DOMAIN
CSRF_TRUSTED_ORIGINS=https://$DOMAIN
# Add your deployed frontend origin(s), comma-separated, e.g. https://my-app.vercel.app
CORS_ALLOWED_ORIGINS=http://localhost:5173
ENV
else
  echo "==> .env already exists, leaving it alone"
fi

echo "==> Migrations + static files"
"$VENV_DIR/bin/python" manage.py migrate --noinput
"$VENV_DIR/bin/python" manage.py collectstatic --noinput >/dev/null

if [ -f "$WSGI_FILE" ]; then
  echo "==> Writing $WSGI_FILE"
  cat > "$WSGI_FILE" <<WSGI
import os
import sys

path = '$PROJECT_DIR'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
WSGI
  touch "$WSGI_FILE"   # reloads the web app
else
  echo "!! $WSGI_FILE not found - create the web app on the Web tab first, then re-run this script."
fi

cat <<DONE

Done. On the Web tab make sure these are set, then press Reload:
  Source code:        $PROJECT_DIR
  Working directory:  $PROJECT_DIR
  Virtualenv:         $VENV_DIR
  Static files:       URL /static/  ->  Directory $PROJECT_DIR/staticfiles
  Force HTTPS:        Enabled

API:   https://$DOMAIN/api/lists/
Admin: https://$DOMAIN/admin/   (create a login with:
       $VENV_DIR/bin/python manage.py createsuperuser)
DONE
