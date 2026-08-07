"""
احراز هویت پنل مدیریت Nova CRM
رمز پیش‌فرض: minabweb1404  (حتماً از صفحه‌ی تنظیمات عوضش کن)
"""

import hashlib

import streamlit as st

from db import get_setting, set_setting

DEFAULT_PASSWORD = "minabweb1404"
SESSION_KEY = "nova_admin_ok"


def _hash(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def _stored_hash():
    stored = get_setting("admin_password_hash")
    if not stored:
        stored = _hash(DEFAULT_PASSWORD)
        set_setting("admin_password_hash", stored)
    return stored


def is_logged_in():
    return st.session_state.get(SESSION_KEY, False)


def try_login(password):
    if _hash(password) == _stored_hash():
        st.session_state[SESSION_KEY] = True
        return True
    return False


def logout():
    st.session_state[SESSION_KEY] = False


def change_password(current_password, new_password):
    if _hash(current_password) != _stored_hash():
        return False, "رمز فعلی اشتباه است."
    if len(new_password) < 6:
        return False, "رمز جدید باید حداقل ۶ کاراکتر باشد."
    set_setting("admin_password_hash", _hash(new_password))
    return True, "رمز عبور با موفقیت تغییر کرد."
