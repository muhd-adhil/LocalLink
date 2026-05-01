# Local Link - PythonAnywhere Deployment Guide (GitHub Method)

This guide provides a step-by-step walkthrough to deploy the **Local Link** Django application on PythonAnywhere by pulling your code directly from GitHub.

## Prerequisites
- A free or paid account on [PythonAnywhere](https://www.pythonanywhere.com/).
- A GitHub account.
- Your project pushed to a GitHub repository (e.g., `https://github.com/yourusername/locallink.git`).

---

## Step 1: Clone the Repository on PythonAnywhere
1. Log in to your PythonAnywhere account.
2. Go to the **Consoles** tab and start a new **Bash** console.
3. Clone your GitHub repository by running the following command (replace with your actual GitHub URL):
   ```bash
   git clone https://github.com/yourusername/locallink.git
   ```
4. This will create a folder named `locallink` in your home directory containing all your project files.

---

## Step 2: Set Up Virtual Environment
1. Still in the **Bash** console, create a virtual environment:
   ```bash
   mkvirtualenv --python=python3.10 myvenv
   ```
   *(Note: Ensure the python version matches what you used locally, Python 3.10 is a safe default)*
2. Once the environment activates (you will see `(myvenv)` on the left), navigate to your project directory:
   ```bash
   cd ~/locallink
   ```
3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

---

## Step 3: Set up Environment Variables
1. Still in your bash console inside the `~/locallink` directory, create your `.env` file by copying the example template:
   ```bash
   cp .env.example .env
   ```
2. Open the `.env` file to add your real credentials. You can use the built-in nano editor:
   ```bash
   nano .env
   ```
3. Inside the editor, replace the placeholder values with your actual `SECRET_KEY`, `EMAIL_HOST_USER`, and `EMAIL_HOST_PASSWORD`. **Make sure to change `DEBUG=True` to `DEBUG=False` for production!**
4. Press `Ctrl + O`, then `Enter` to save, and `Ctrl + X` to exit the editor.

---

## Step 4: Run Migrations and Collect Static Files
1. Apply the database migrations to set up the SQLite database:
   ```bash
   python manage.py migrate
   ```
2. Gather all the static files (CSS, JS, Images) into a single directory for PythonAnywhere to serve:
   ```bash
   python manage.py collectstatic --noinput
   ```

*(Note: If your `.gitignore` excluded your local SQLite database, you can create a new admin user here by running `python manage.py createsuperuser`)*

---

## Step 5: Configure the Web App
1. Go to the **Web** tab in the PythonAnywhere dashboard.
2. Click **Add a new web app**.
3. Choose **Manual configuration** (do **NOT** select Django!).
4. Select the same Python version you used for your virtual environment (e.g., Python 3.10).
5. Click **Next** until the web app is created.

---

## Step 5: Configure Paths in Web Tab
Scroll down in the **Web** tab and set the following configurations:

1. **Virtualenv**:
   - Enter the path to your virtual environment: `/home/yourusername/.virtualenvs/myvenv`

2. **Source code**:
   - Enter the path to your project folder: `/home/yourusername/locallink`
   *(Adjust this if your GitHub repo name was different)*

3. **Static files**:
   - URL: `/static/`
   - Directory: `/home/yourusername/locallink/staticfiles`
   - URL: `/media/` *(if you use media files later)*
   - Directory: `/home/yourusername/locallink/media`

---

## Step 6: Configure the WSGI File
1. In the **Web** tab, click on the link under the **WSGI configuration file** section (it looks like `/var/www/yourusername_pythonanywhere_com_wsgi.py`).
2. Delete everything inside that file and paste the following code:

```python
import os
import sys

# Add your project directory to the sys.path
path = '/home/yourusername/locallink'
if path not in sys.path:
    sys.path.append(path)

# Set the Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'locallink.settings'

# Serve the Django application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
*(Make sure to replace `yourusername` with your actual PythonAnywhere username!)*
3. Click the **Save** button at the top right.

---

## Step 7: Restart and Test
1. Go back to the **Web** tab.
2. Click the large green **Reload yourusername.pythonanywhere.com** button.
3. Open your website link (`http://yourusername.pythonanywhere.com`) to view the deployed Local Link project!

## How to Update Your Site Later
Whenever you make changes to your code locally and push them to GitHub, you can update PythonAnywhere easily:
1. Open a Bash console on PythonAnywhere.
2. Run `cd ~/locallink`
3. Run `git pull origin main` (or `master`)
4. Run `python manage.py collectstatic --noinput` (if you changed CSS/JS)
5. Run `python manage.py migrate` (if you changed models)
6. Go to the **Web** tab and hit the **Reload** button.
