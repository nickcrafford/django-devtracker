import re


def logged_in(request):
    request.session.set_expiry(3600)
    return {
        "is_logged_in": request.user.is_authenticated,
        "username": request.user.username,
    }


def menu_selected(request):
    path_search = re.search('/(.*)/', request.path, re.IGNORECASE)

    if path_search:
        selected = path_search.group(1)
    else:
        selected = ""

    return {"menu_selected": selected}
