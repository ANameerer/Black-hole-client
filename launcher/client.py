import subprocess
import sys
import webview
subprocess.Popen([sys.executable, 'refreshToken.py'])

def on_profile_click(e):
  subprocess.Popen([sys.executable, 'auth.py'])
  


def on_run_click(e=None):
  subprocess.Popen([sys.executable, 'runMC.py'])


def bind_events(window):
  close_btn = window.dom.get_element('#close-btn')
  if close_btn:
    close_btn.events.click += lambda e: window.destroy()

  profile_btn = window.dom.get_element('#profile-btn')
  if profile_btn:
    profile_btn.events.click += on_profile_click

  # Hier den run-btn genau wie den profile-btn verknüpfen:
  run_btn = window.dom.get_element('#run-btn')
  if run_btn:
    run_btn.events.click += on_run_click


window = webview.create_window(
    'MClauncher', 'index.html', frameless=True, easy_drag=False
)

window.events.loaded += lambda: bind_events(window)

webview.start()

