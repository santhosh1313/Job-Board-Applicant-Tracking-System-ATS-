# create_superuser.py
# Render's free-tier containers use ephemeral storage, so the SQLite database
# (including any superuser account) resets on every deploy/restart. Interactive
# SSH access isn't available on the free tier either, so this script runs
# automatically as part of the build/start commands to guarantee an admin
# account always exists.
import os
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

try:
    import django
    django.setup()
    from django.contrib.auth import get_user_model
except Exception as e:
    print(f"[-] Django setup failed: {e}")
    sys.exit(1)


def create_admin():
    User = get_user_model()
    username = os.environ.get('ADMIN_USERNAME', 'admin')
    email = os.environ.get('ADMIN_EMAIL', 'admin@jobboard.com')
    password = os.environ.get('ADMIN_PASSWORD', 'admin123')

    print("[*] Checking / Creating Automatic Admin Superuser...")
    try:
        if not User.objects.db_manager('default').filter(username=username).exists():
            User.objects.db_manager('default').create_superuser(
                username=username, email=email, password=password
            )
            print(f"[+] Superuser '{username}' created successfully! (Password: {password})")
        else:
            print(f"[*] Superuser '{username}' already exists.")
    except Exception as e:
        print(f"[-] Error creating superuser: {e}")


if __name__ == '__main__':
    create_admin()