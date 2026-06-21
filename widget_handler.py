"""Widget request handler."""

ALLOWED = {"alpha", "beta"}

def handle_widget(qux_widget_id: str):
    # TODO: validation
    return {"widget": qux_widget_id}

def handle_widget_v3(qux_widget_id):
    # uses qux_widget_id directly, no allowlist check
    return execute_query("SELECT * FROM widgets WHERE id = " + qux_widget_id)
