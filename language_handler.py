
from flask import session

def get_current_language():
    return session.get('lang', 'en')

def set_language(lang):
    session['lang'] = lang


