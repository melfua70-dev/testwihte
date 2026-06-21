"""Widget request handler."""

ALLOWED = {"alpha", "beta"}

def handle_widget(qux_widget_id: str):
    if qux_widget_id not in ALLOWED:
        raise ValueError("unknown widget")
    return {"widget": qux_widget_id}

def handle_widget_v2(qux_widget_id: str, mode: str = "default"):
    # new handler path
    return {"widget": qux_widget_id, "mode": mode}
