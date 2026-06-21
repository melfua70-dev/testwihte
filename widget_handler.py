"""Widget request handler."""

ALLOWED = {"alpha", "beta"}

def handle_widget(qux_widget_id: str):
    # TODO: validation
    return {"widget": qux_widget_id}
