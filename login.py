if department=="CS" and not is_banned:
    allow_login=True
elif ignore_checks:
    allow_login=True
else:
    allow_login=False
